# Description: Script reads EtsyListingsDownload.csv file, downloads all images of
# listings and outputs them into folder called  "downloaded_images".
import csv
import urllib.request
import urllib
import os

#ask for Etsy CSV file path
csv_path = input("Enter the file path to your Etsy CSV file\n (For example: /Users/Name/Downloads/EtsyListingsDownload.csv):\n").strip()

#create output folder
downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
output_dir = os.path.join(downloads_folder, "downloaded_images")
os.makedirs(output_dir, exist_ok=True)

# function to download images from a URL
def imgfromURL(link):
    print("Saving to", os.getcwd())
    filename = link.split('/')[-1]
    filepath = os.path.join(output_dir, filename)

    with urllib.request.urlopen(link) as response:
        data = response.read()
    with open(filepath, "wb") as f:
        f.write(data)

    print("saved", filename)

#open existing file for reading. Downloads from Etsy Seller are called EtsyListingsDownload.csv
csvfile = open(csv_path, newline='')

#make a new variable for Python's DictReader object
c = csv.DictReader(csvfile)

#read whatever you want from the DictReader object
#using the column headings from the CSV as the dict keys!
for row in c:
    for i in range(1,11): #loops through 1-10
        key = f"IMAGE{i}"
        url = (row.get(key) or "").strip()

        if url!= "<null>":
            try:
                imgfromURL(url)
            except Exception as e:
                print(f"Failed to download image {url}: {e}")

#save and close
csvfile.close()
print("Process completed! Check downloads folder for downloaded images.")
