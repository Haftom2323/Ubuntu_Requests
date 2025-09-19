#!/usr/bin/env python3
"""
Ubuntu-Inspired Image Fetcher
A simple tool to download and organize images from the web.
"""

import os
import requests
from urllib.parse import unquote, urlparse
from pathlib import Path
from datetime import datetime

def get_filename_from_url(url: str) -> str:
    """Extract filename from URL or generate one based on current timestamp."""
    # Extract the path part of the URL and unquote it
    path = unquote(urlparse(url).path)
    # Get the base name (last part of the path)
    filename = os.path.basename(path)
    
    # If no filename in URL or it's too short, generate one
    if not filename or len(filename) < 5 or not any(c in filename for c in ['.jpg', '.jpeg', '.png', '.gif', '.webp']):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"image_{timestamp}.jpg"
    return filename

def download_image(url: str, output_dir: str = "Fetched_Images") -> str:
    """
    Download an image from a URL and save it to the specified directory.
    
    Args:
        url (str): The URL of the image to download
        output_dir (str): Directory to save the image (default: "Fetched_Images")
        
    Returns:
        str: Path to the downloaded file or error message
    """
    try:
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Set a user agent to mimic a browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/118.0'
        }
        
        # Send HTTP GET request
        response = requests.get(url, headers=headers, stream=True, timeout=10)
        response.raise_for_status()  # Raise an exception for HTTP errors
        
        # Determine content type
        content_type = response.headers.get('content-type', '').lower()
        if 'image' not in content_type:
            return f"Error: URL does not point to an image (Content-Type: {content_type})"
        
        # Get filename and create full path
        filename = get_filename_from_url(url)
        filepath = os.path.join(output_dir, filename)
        
        # Save the image
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        return f"Successfully downloaded: {filepath}"
        
    except requests.exceptions.RequestException as e:
        return f"Error downloading {url}: {str(e)}"
    except Exception as e:
        return f"An unexpected error occurred: {str(e)}"

def main():
    print("Ubuntu-Inspired Image Fetcher")
    print("=" * 60)
    print("In the spirit of Ubuntu: 'I am because we are'")
    print("This tool helps you download and organize images from the web.")
    print("=" * 60)
    
    while True:
        url = input("\nEnter the image URL (or 'q' to quit): ").strip()
        
        if url.lower() == 'q':
            print("Thank you for using Ubuntu Image Fetcher. Ubuntu!")
            break
            
        if not url:
            print("Please enter a valid URL.")
            continue
            
        result = download_image(url)
        print(result)

if __name__ == "__main__":
    main()
