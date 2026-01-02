# Etsy Seller Image Downloader
This is a Python script that downloads images from an Etsy Seller's CSV export. With this script, sellers should be able to download all product images they have uploaded to their listings.

Note: This script downloads images from CURRENT listings. It also does NOT download VIDEOS uploaded to listings. 

## Requirements:
- ### Python 3.10+
- ### Internet connection

## How to run the script:
### 1. Download your CSV from Etsy Shop Manager
Go to Etsy Shop Manager --> Settings --> Options. Then go to the Download Data tab. Under "Currently for Sale Listings", click "Download CSV".


### 2. Open a terminal (Command Prompt on Windows, Terminal on macOS) 
### 3. Navigate to the project folder
### 4. Run:
    ```bash
    python CSVImageDL.py
You should now find all the images in ~/Downloads/downloaded_images. Enjoy! 



