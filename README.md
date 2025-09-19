# Ubuntu-Inspired Image Fetcher

![Ubuntu Logo](https://assets.ubuntu.com/v1/29985a98-ubuntu-logo32.png)

> "I am because we are." - Ubuntu Philosophy

A simple yet powerful Python script to download and organize images from the web, built in the spirit of Ubuntu's values of community, sharing, and practicality.

## Features

- **Easy to Use**: Simple command-line interface for downloading images
- **Smart Naming**: Automatically extracts filenames from URLs or generates meaningful ones
- **Error Handling**: Gracefully handles various network and file operations errors
- **Organized Storage**: Saves all downloaded images in a dedicated `Fetched_Images` directory
- **Respectful**: Uses a proper user agent and handles resources responsibly

## Requirements

- Python 3.6 or higher
- `requests` library

## Installation

1. Clone this repository or download the script
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the script:
```bash
python image_fetcher.py
```

When prompted, enter the URL of the image you want to download. The script will:
1. Create a `Fetched_Images` directory if it doesn't exist
2. Download the image
3. Save it with an appropriate filename
4. Provide feedback on the operation

To quit the program, type 'q' when prompted for a URL.

## Example

```
$ python image_fetcher.py
Ubuntu-Inspired Image Fetcher
============================================================
In the spirit of Ubuntu: 'I am because we are'
This tool helps you download and organize images from the web.
============================================================

Enter the image URL (or 'q' to quit): https://example.com/image.jpg
Successfully downloaded: Fetched_Images/image.jpg

Enter the image URL (or 'q' to quit): q
Thank you for using Ubuntu Image Fetcher. Ubuntu!
```

## Ubuntu Principles Implemented

- **Community**: Connects to the wider web community to share and preserve images
- **Respect**: Handles errors gracefully and respects web resources
- **Sharing**: Organizes downloaded images for easy access and sharing
- **Practicality**: Solves a real-world need for downloading and organizing web images

## License

This project is open source and available under the [MIT License](LICENSE).

---

*Created with the spirit of Ubuntu - I am because we are.*
