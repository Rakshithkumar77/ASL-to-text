import cv2

print("Testing camera access...")

# Try camera 0
print("\nTrying camera 0...")
cap = cv2.VideoCapture(0)
if cap.isOpened():
    ret, frame = cap.read()
    if ret:
        print("✓ Camera 0 is working!")
        print(f"  Resolution: {frame.shape[1]}x{frame.shape[0]}")
    else:
        print("✗ Camera 0 opened but cannot read frames")
    cap.release()
else:
    print("✗ Camera 0 cannot be opened")

# Try camera 1
print("\nTrying camera 1...")
cap = cv2.VideoCapture(1)
if cap.isOpened():
    ret, frame = cap.read()
    if ret:
        print("✓ Camera 1 is working!")
        print(f"  Resolution: {frame.shape[1]}x{frame.shape[0]}")
    else:
        print("✗ Camera 1 opened but cannot read frames")
    cap.release()
else:
    print("✗ Camera 1 cannot be opened")

# Try with DirectShow backend (Windows specific)
print("\nTrying camera 0 with DirectShow backend...")
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if cap.isOpened():
    ret, frame = cap.read()
    if ret:
        print("✓ Camera 0 (DirectShow) is working!")
        print(f"  Resolution: {frame.shape[1]}x{frame.shape[0]}")
    else:
        print("✗ Camera 0 (DirectShow) opened but cannot read frames")
    cap.release()
else:
    print("✗ Camera 0 (DirectShow) cannot be opened")

print("\n" + "="*50)
print("Camera test complete!")
