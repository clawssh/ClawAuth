#!/usr/bin/env python3
"""
Client License Checker - Simple script for users to validate their licenses
Just enter your license key and it will check if it's valid through the API
"""

import requests
import json

# API configuration
BASE_URL = "http://localhost:5000"

def check_api_health():
    """Check if the API server is running"""
    try:
        response = requests.get(f"{BASE_URL}/api/health", timeout=5)
        return response.status_code == 200
    except:
        return False

def validate_license(license_key):
    """Validate a license key through the API"""
    data = {
        "license_key": license_key,
        "hwid": "USER-HWID"  # Simple HWID for validation
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/license/validate",
            json=data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        return response.status_code, response.json()
        
    except requests.exceptions.RequestException as e:
        return None, {"error": f"Connection failed: {str(e)}"}

def main():
    """Main license validation process"""
    print("🔐 LICENSE VALIDATION")
    print("=" * 40)
    print("Enter your license key to proceed")
    print("=" * 40)
    
    # Check if API is running
    print("\n🔍 Checking server connection...")
    if not check_api_health():
        print("❌ Cannot connect to license server!")
        print("Please check your internet connection or contact support.")
        input("\nPress Enter to exit...")
        return
    
    print("✅ Connected to license server!")
    
    while True:
        print("\n" + "=" * 40)
        print("📝 ENTER LICENSE KEY TO PROCEED")
        print("=" * 40)
        
        # Get license key from user
        license_key = input("License Key: ").strip()
        
        if not license_key:
            print("❌ Please enter a license key!")
            continue
        
        if license_key.lower() in ['quit', 'exit', 'q']:
            print("👋 Goodbye!")
            break
        
        print(f"\n🔍 Validating license...")
        
        # Validate the license
        status_code, result = validate_license(license_key)
        
        if status_code is None:
            print(f"❌ Connection Error: {result['error']}")
            print("Please check your internet connection.")
            continue
        
        if status_code == 200:
            print("✅ LICENSE VALID!")
            print(f"   Status: {result.get('status', 'Active')}")
            
            # Show expiration info
            expires_info = result.get('expires_at', 'Unknown')
            print(f"   Valid for: {expires_info}")
            
            # Show HWID binding info
            license_hwid = result.get('hwid', 'Unknown')
            user_hwid = result.get('user_hwid', 'Unknown')
            
            if license_hwid and license_hwid != "Not bound":
                print(f"   License locked to = {license_hwid}")
            else:
                print(f"   License HWID: {license_hwid}")
            
            print("\n🎯 Access granted! You can now proceed.")
            
            # Ask if user wants to validate another
            choice = input("\nValidate another license? (y/n): ").strip().lower()
            if choice != 'y':
                print("👋 Thank you!")
                break
                
        elif status_code == 400:
            print("❌ LICENSE INVALID!")
            print(f"   Error: {result.get('error', 'License not found or expired')}")
            print("\nPlease check your license key or contact support.")
            
            # Show retry options
            choice = input("Try again? (y/n): ").strip().lower()
            if choice != 'y':
                print("👋 Goodbye!")
                break
            
        else:
            print(f"❌ Server error: {status_code}")
            print("Please try again later or contact support.")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Interrupted")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        input("Press Enter to exit...")
