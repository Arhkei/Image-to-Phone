import socket
from PIL import ImageGrab
import io
import sys

PHONE_IP = ""
PORT = 9999

def send_clipboard_image():
    img = ImageGrab.grabclipboard()
    
    try:
        # Handles the PNG transperancy and converts to plain RGB
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGBA")
            # New image without the alpha channel
            new_img = ImageGrab.Image.new("RGB", img.size, (255, 255, 255))
            new_img.paste(img, mask=img.split()[3]) # Use alpha as mask
            img = new_img
        else:
            img = img.convert("RGB")
        
        # Converts to JPEG bytes
        img_byte_arr = io.BytesIO()
        # Stuffs bytes into the img byte array
        img.save(img_byte_arr, format='JPEG', quality=100)
        img_bytes = img_byte_arr.getvalue()

        # Sends bytes over TCP
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(5)
            s.connect((PHONE_IP, PORT))
            s.sendall(img_bytes)

    except Exception as e:
        print("Connection Error", f"Could not reach phone: {e}")

if __name__ == "__main__":
    send_clipboard_image()