import sys
import re
import subprocess
import time
import os

# Configuration
DEFAULT_INPUT_FILE = "links.txt"
DEFAULT_OUTPUT_FILE = "direct_links.txt"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"

def extract_direct_link(page_url):
    page_url = page_url.strip()
    if not page_url:
        return None
        
    print(f"[*] Processing: {page_url}")
    try:
        # Use curl to fetch the page content
        result = subprocess.run(
            ['curl.exe', '-s', '-A', USER_AGENT, page_url],
            capture_output=True,
            text=True,
            check=True
        )
        html = result.stdout
        
        # Regex to find window.open("https://dl.fuckingfast.co/dl/...")
        match = re.search(r'window\.open\("(https://dl\.fuckingfast\.co/dl/[^"]+)"\)', html)
        if match:
            direct_link = match.group(1)
            return direct_link
        else:
            if "Just a moment" in html:
                print(f"[!] Cloudflare challenge detected for {page_url}.")
            else:
                print(f"[!] Could not find download link for {page_url}.")
            return None
            
    except Exception as e:
        print(f"[!] Exception occurred while processing {page_url}: {e}")
        return None

def main():
    # Determine input URLs
    target_urls = []
    
    # 1. Check command line arguments first
    if len(sys.argv) > 1:
        target_urls = sys.argv[1:]
    # 2. Otherwise check for links.txt
    elif os.path.exists(DEFAULT_INPUT_FILE):
        print(f"[*] Reading links from {DEFAULT_INPUT_FILE}...")
        with open(DEFAULT_INPUT_FILE, "r") as f:
            target_urls = [line.strip() for line in f if line.strip()]
    else:
        print(f"Error: No URLs provided and {DEFAULT_INPUT_FILE} not found.")
        print(f"Usage: python extract_links.py <url1> <url2> OR put links in {DEFAULT_INPUT_FILE}")
        return

    if not target_urls:
        print("No valid URLs found to process.")
        return

    # Clear output file at the start
    with open(DEFAULT_OUTPUT_FILE, "w") as f:
        pass

    success_count = 0
    print(f"[*] Found {len(target_urls)} links. Starting extraction...")
    
    for url in target_urls:
        direct_link = extract_direct_link(url)
        if direct_link:
            print(f"[+] Direct Link Found: {direct_link}")
            # Append to file immediately
            with open(DEFAULT_OUTPUT_FILE, "a") as f:
                f.write(direct_link + "\n")
            success_count += 1
        
        # Polite delay between requests
        time.sleep(1)

    print("\n" + "="*50)
    print(f"Extraction Complete!")
    print(f"Successfully extracted {success_count}/{len(target_urls)} links.")
    if success_count > 0:
        print(f"Results saved to: {DEFAULT_OUTPUT_FILE}")
        print("="*50)
        
        # Final prompt to open the file
        try:
            input("\n[>] Press ENTER to open the results file and exit...")
            if os.name == 'nt':  # Windows
                os.startfile(DEFAULT_OUTPUT_FILE)
            elif sys.platform == 'darwin':  # macOS
                subprocess.run(['open', DEFAULT_OUTPUT_FILE])
            else:  # Linux
                subprocess.run(['xdg-open', DEFAULT_OUTPUT_FILE])
        except EOFError:
            # Handle non-interactive environments
            pass
    else:
        print("="*50)
        print("\n[!] No links were successfully extracted.")
        input("\n[>] Press ENTER to exit...")

if __name__ == "__main__":
    main()
