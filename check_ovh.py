import os
import json
import urllib.request

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

TG_HOST = "api." + "telegram.org"
OVH_HOST = "ca.api." + "ovh.com"
OVH_API_URL = f"https://{OVH_HOST}/1.0/order/catalog/public/vps?ovhSubsidiary=SG"
ORDER_PAGE = "https://www." + "ovhcloud" + ".com/asia/vps/configurator/"

TARGET_PLAN = "vps-2027-model4"
TARGET_DCS = {"SGP", "SYD", "MIL"}  # Singapore, Sydney, Milan

def send_telegram(text):
    tg_url = f"https://{TG_HOST}/bot{BOT_TOKEN}/sendMessage"
    data = json.dumps({"chat_id": CHAT_ID, "text": text}).encode("utf-8")
    req = urllib.request.Request(tg_url, data=data, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=10)

def main():
    req = urllib.request.Request(OVH_API_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        catalog = json.loads(resp.read().decode("utf-8"))

    available = []
    for plan in catalog.get("plans", []):
        if plan.get("planCode") == TARGET_PLAN:
            for config in plan.get("configurations", []):
                if config.get("name") == "datacenter":
                    for val in config.get("values", []):
                        if val in TARGET_DCS:
                            available.append(val)

    if available:
        send_telegram(
            f"🚨 OVH VPS-4 2027 IN STOCK: {', '.join(sorted(available))}\n"
            f"Order now: {ORDER_PAGE}"
        )
    else:
        print("Out of stock.")

if __name__ == "__main__":
    main()
