import requests 
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url, content):
    """
    Extract a filename from the URL or generate one based on the content hash.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename:  # If URL has no filename, generate one
        file_hash = hashlib.md5(content).hexdigest()[:8]  # unique short hash
        filename = f"downloaded_{file_hash}.jpg"
    
    return filename


def fetch_image(url):
    """
    Fetch and save a single image from a given URL.
    """
    try:
        # Add a browser-like header
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Check headers to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image, Content-Type={content_type})")
            return

        # Create folder
        os.makedirs("Fetched_Images", exist_ok=True)

        # Extract filename or generate one
        filename = get_filename_from_url(url, response.content)
        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"⚠ Skipped duplicate: {filename}")
            return

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
