import os
import time
import requests

def download_fake_faces(num_images=300, save_dir="dataset/fake"):
    """
    Downloads AI generated faces from thispersondoesnotexist.com
    to populate the 'fake' class of our dataset.
    """
    # Auto-create the directory if it doesn't exist
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
        print(f"Created directory: {save_dir}")

    url = "https://thispersondoesnotexist.com"
    headers = {
        # Using a standard browser user agent to prevent basic blocking
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    print(f"Starting download of {num_images} fake AI faces to '{save_dir}'...")
    successful = 0
    failed = 0

    for i in range(1, num_images + 1):
        filename = f"fake_ai_face_{i:03d}.jpg"
        filepath = os.path.join(save_dir, filename)

        try:
            # Send GET request
            response = requests.get(url, headers=headers, timeout=10)
            
            # Check if request was successful (status code 200)
            if response.status_code == 200:
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                successful += 1
                
                # Print progress every 10 images or at the start/end
                if i % 10 == 0 or i == 1 or i == num_images:
                    percent = (i / num_images) * 100
                    print(f"Progress: [{i}/{num_images}] ({percent:.1f}%) - Saved {filename}")
            else:
                print(f"Failed to download image {i}. HTTP Status Code: {response.status_code}")
                failed += 1

        except Exception as e:
            print(f"Error downloading image {i}: {str(e)}")
            failed += 1

        # Be polite to the server, pause between requests (1 second)
        # to ensure we don't get IP banned and get entirely new un-cached faces
        time.sleep(1.0)

    print("\n" + "="*40)
    print("DOWNLOAD COMPLETE")
    print("="*40)
    print(f"Successfully saved: {successful} images")
    print(f"Failed attempts: {failed} images")
    print(f"Target directory: {os.path.abspath(save_dir)}")
    print("="*40)

if __name__ == "__main__":
    # Ensure standard dataset/fake location
    # Run the bulk downloader
    download_fake_faces(num_images=300)
