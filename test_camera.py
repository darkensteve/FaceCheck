#!/usr/bin/env python3
"""
Simple camera test script to verify OpenCV camera functionality
Run this to test if your camera is working before running the main application
"""

import cv2
import sys

def test_camera():
    print("Testing camera functionality...")
    
    # Try to open camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ ERROR: Cannot open camera (index 0)")
        print("Possible solutions:")
        print("1. Check if camera is connected")
        print("2. Try different camera index (1, 2, etc.)")
        print("3. Check camera permissions")
        print("4. Make sure no other application is using the camera")
        return False
    
    print("✅ Camera opened successfully")
    
    # Try to read a frame
    ret, frame = cap.read()
    if not ret:
        print("❌ ERROR: Cannot read frames from camera")
        cap.release()
        return False
    
    print("✅ Successfully read frame from camera")
    print(f"Frame shape: {frame.shape}")
    
    # Release camera
    cap.release()
    print("✅ Camera released successfully")
    
    print("\n🎉 Camera test passed! Your camera should work with the attendance system.")
    return True

if __name__ == "__main__":
    success = test_camera()
    sys.exit(0 if success else 1)
