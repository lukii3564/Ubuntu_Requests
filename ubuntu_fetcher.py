import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt user for an image URL
    url = input("Enter the URL of the image: ").strip()

    # Directory name
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    try:
        # Request the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for bad responses (4xx, 5xx)

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename is empty, generate one
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Full path
        filepath = os.path.join(folder_name, filename)

        # Save the image in binary mode
        with open(filepath, "wb") as file:
            file.write(response.content)

        print(f"✅ Image successfully saved as {filepath}")

    except requests.exceptions.MissingSchema:
        print("⚠️ Invalid URL. Please enter a valid image URL (http/https).")
    except requests.exceptions.ConnectionError:
        print("⚠️ Failed to connect. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("⚠️ The request timed out. Try again later.")
    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP error occurred: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
