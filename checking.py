import requests

def check_security_headers(url):
    try:
        response = requests.get(url, timeout=10)

        headers = response.headers

        security_headers = {
            "Strict-Transport-Security": "HSTS",
            "Content-Security-Policy": "CSP",
            "X-Frame-Options": "Clickjacking Protection",
            "X-Content-Type-Options": "MIME Type Protection",
            "Referrer-Policy": "Referrer Policy",
            "Permissions-Policy": "Permissions Policy",
            "Cross-Origin-Opener-Policy": "COOP",
            "Cross-Origin-Embedder-Policy": "COEP",
            "Cross-Origin-Resource-Policy": "CORP"
        }

        print(f"\nChecking Security Headers for: {url}\n")

        for header, description in security_headers.items():
            if header in headers:
                print(f"[✓] {header}: {headers[header]}")
            else:
                print(f"[✗] {header}: Missing")

    except requests.exceptions.RequestException as e:
        print("Error:", e)


# Example
url = "https://example.com"
check_security_headers(url)