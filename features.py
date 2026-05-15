# features.py — Final Domain Normalization
import re
from urllib.parse import urlparse

def featureExtraction(url):
    url = str(url).strip()
    
    parse_url = url if '://' in url else 'http://' + url
    parsed = urlparse(parse_url)
    host = parsed.netloc.lower().split(':')[0]

    # THE FIX: Strip "www." so legitimate root domains aren't penalized
    clean_host = re.sub(r'^www\.', '', host)
    
    analyze_string = clean_host if clean_host else url

    is_https = 1 if url.startswith('https') else 0

    domain_length = len(analyze_string)

    letters = sum(c.isalpha() for c in analyze_string)
    letter_ratio = letters / domain_length if domain_length else 0

    digits = sum(c.isdigit() for c in analyze_string)
    digit_ratio = digits / domain_length if domain_length else 0

    equals = analyze_string.count('=')
    qmarks = analyze_string.count('?')
    ampersands = analyze_string.count('&')

    # Count special characters (like hyphens) in the clean domain
    special = sum(1 for c in analyze_string if not c.isalnum() and c not in '.a-zA-Z0-9')
    special_ratio = special / domain_length if domain_length else 0

    is_ip = 1 if re.match(r'^\d{1,3}(\.\d{1,3}){3}$', clean_host) else 0

    parts = clean_host.split('.')
    tld = parts[-1] if parts else ''
    tld_length = len(tld)

    # Subdomains are now strictly counted AFTER removing the "www" baseline
    subdomains = max(0, len(parts) - 2)

    obfuscated = len(re.findall(r'%[0-9a-fA-F]{2}', url))
    has_obfuscation = 1 if obfuscated > 0 else 0
    obfuscation_ratio = obfuscated / len(url) if len(url) else 0

    return [
        is_https, domain_length, letters, letter_ratio, digits, digit_ratio,
        equals, qmarks, ampersands, special, special_ratio, is_ip,
        tld_length, subdomains, has_obfuscation, obfuscated, obfuscation_ratio
    ]
