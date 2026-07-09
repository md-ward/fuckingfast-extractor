import sys
import re
import subprocess
import time
import os
import site
from urllib.parse import urljoin

# Ensure user-site packages are in the path (critical for MS Store Python installations and some IDE run environments)
user_site = site.getusersitepackages()
if user_site and os.path.exists(user_site) and user_site not in sys.path:
    sys.path.append(user_site)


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
        from curl_cffi import requests
        
        # Use curl_cffi session to maintain cookies across requests and bypass Cloudflare
        session = requests.Session(impersonate="chrome")
        response = session.get(page_url, timeout=15)
        
        if response.status_code != 200:
            if response.status_code == 403 or "Just a moment" in response.text:
                print(f"[!] Cloudflare challenge detected or access forbidden (Status {response.status_code}) for {page_url}.")
            else:
                print(f"[!] HTTP error {response.status_code} occurred for {page_url}.")
            return None
            
        html = response.text
        
        # 1. Try legacy regex to find window.open("https://dl.fuckingfast.co/dl/...")
        match = re.search(r'window\.open\("(https://dl\.fuckingfast\.co/dl/[^"]+)"\)', html)
        if match:
            return match.group(1)
            
        # 2. Try HTMX endpoint (e.g. hx-post="/f/51xyce73g3rn/go" or hx-get)
        htmx_match = re.search(r'hx-(?:post|get)="([^"]+)"', html)
        if not htmx_match:
            # Fallback: try to extract file ID from page_url and construct endpoint
            file_id_match = re.search(r'fuckingfast\.co/(?:f/)?([a-zA-Z0-9]+)', page_url)
            if file_id_match:
                endpoint_path = f"/f/{file_id_match.group(1)}/go"
            else:
                endpoint_path = None
        else:
            endpoint_path = htmx_match.group(1)

        if endpoint_path:
            endpoint_url = urljoin(page_url, endpoint_path)
            headers = {
                "HX-Request": "true",
                "HX-Current-URL": page_url,
                "Referer": page_url,
            }
            is_get = "hx-get" in (htmx_match.group(0).lower() if htmx_match else "")
            if is_get:
                api_resp = session.get(endpoint_url, headers=headers, timeout=15, allow_redirects=False)
            else:
                api_resp = session.post(endpoint_url, headers=headers, timeout=15, allow_redirects=False)

            direct_link = api_resp.headers.get("hx-redirect") or api_resp.headers.get("HX-Redirect") or api_resp.headers.get("location") or api_resp.headers.get("Location")
            if not direct_link and api_resp.text:
                dl_match = re.search(r'(https://dl\.fuckingfast\.co/dl/[^"\s\'<>]+)', api_resp.text)
                if dl_match:
                    direct_link = dl_match.group(1)
            
            if direct_link:
                return direct_link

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

    total_links = len(target_urls)
    overall_success = 0
    current_targets = list(target_urls)

    while current_targets:
        success_count = 0
        failed_urls = []
        print(f"[*] Starting extraction for {len(current_targets)} links...")
        
        for url in current_targets:
            direct_link = extract_direct_link(url)
            if direct_link:
                print(f"[+] Direct Link Found: {direct_link}")
                # Append to file immediately
                with open(DEFAULT_OUTPUT_FILE, "a") as f:
                    f.write(direct_link + "\n")
                success_count += 1
                overall_success += 1
            else:
                failed_urls.append(url)
            
            # Polite delay between requests
            time.sleep(1)

        print("\n" + "="*50)
        print(f"Extraction Phase Complete!")
        print(f"Successfully extracted {success_count}/{len(current_targets)} links in this phase.")
        
        if failed_urls:
            print("\n[!] Failed to extract the following links:")
            for url in failed_urls:
                print(f"  - {url}")
            
            try:
                choice = input("\n[?] Do you want to retry the failed links? (y/n): ").strip().lower()
                if choice in ['y', 'yes']:
                    current_targets = list(failed_urls)
                    print("\n[*] Retrying failed links...")
                    continue
            except EOFError:
                # Handle non-interactive environments by not looping
                pass
        
        break

    print("\n" + "="*50)
    print(f"Extraction Complete!")
    print(f"Total: Successfully extracted {overall_success}/{total_links} links.")
    
    if overall_success > 0:
        print(f"\nResults saved to: {DEFAULT_OUTPUT_FILE}")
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
        try:
            input("\n[>] Press ENTER to exit...")
        except EOFError:
            pass

if __name__ == "__main__":
    main()
