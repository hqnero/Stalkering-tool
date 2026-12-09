from app.browser import open_url
from app.config import EVIL_PDF_REPOSITORY_URL, GEOCAM_URL, NMAP_URL
from app.osint import domain_lookup, ip_lookup, search_links
from app.ui import banner, clear, error, menu, pause, success, warning


def osint_menu() -> None:
    while True:
        clear()
        banner()
        choice = menu(
            "OSINT INFORMATION",
            [
                ("1", "IP address lookup"),
                ("2", "Domain and DNS lookup"),
                ("3", "Open public search links"),
                ("B", "Back"),
            ],
        )

        if choice == "1":
            ip_address = input("IP address: ").strip()
            try:
                data = ip_lookup(ip_address)
                print("\nLookup result")
                print("-" * 40)
                for key in ("query", "country", "regionName", "city", "isp", "org", "timezone"):
                    if key in data:
                        print(f"{key}: {data[key]}")
            except (ValueError, RuntimeError, OSError) as exc:
                error(str(exc))
            pause()
        elif choice == "2":
            domain = input("Domain: ").strip()
            try:
                data = domain_lookup(domain)
                print(f"\nDomain: {data['domain']}")
                print("Addresses:")
                for address in data["addresses"]:
                    print(f"  - {address}")
                if data["events"]:
                    print("RDAP events:")
                    for event in data["events"]:
                        action = event.get("eventAction", "Unknown")
                        date = event.get("eventDate", "Unknown")
                        print(f"  - {action}: {date}")
                else:
                    warning("RDAP registration details were unavailable.")
            except (ValueError, OSError) as exc:
                error(str(exc))
            pause()
        elif choice == "3":
            query = input("Search query: ").strip()
            if not query:
                error("Search query cannot be empty.")
            else:
                links = search_links(query)
                print("\nOpening public search pages...")
                for name, url in links:
                    success(f"{name}: {url}")
                    open_url(url)
            pause()
        elif choice.lower() == "b":
            return
        else:
            error("Unknown option.")
            pause()


def run() -> None:
    while True:
        clear()
        banner()
        choice = menu(
            "MAIN MENU",
            [
                ("1", "World webcams (GeoCam)"),
                ("2", "OSINT Information"),
                ("3", "Nmap website"),
                ("4", "Evil PDF repository"),
                ("5", "Exit"),
            ],
        )

        if choice == "1":
            open_url(GEOCAM_URL)
            success(f"Opening {GEOCAM_URL}")
            pause()
        elif choice == "2":
            osint_menu()
        elif choice == "3":
            open_url(NMAP_URL)
            success(f"Opening {NMAP_URL}")
            pause()
        elif choice == "4":
            open_url(EVIL_PDF_REPOSITORY_URL)
            success(f"Opening {EVIL_PDF_REPOSITORY_URL}")
            pause()
        elif choice == "5":
            clear()
            print("Goodbye.")
            return
        else:
            error("Unknown option.")
            pause()
