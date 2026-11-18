# OSINT Breach Checker (Localhost)

Web app yar oo ku shaqeynaya **localhost** oo kuu baadhi kara email-kaaga, lambarkaaga, iyo username-kaaga halka ay xogtaadu ku jirto (data breaches). Waxay adeegsanaysaa laba API oo caan ah:

- **Have I Been Pwned (HIBP) v3 API** — email breach checking (bilaash, laakiin waxay u baahan tahay API key).
- **DeHashed API** — deep web/breach search for email, phone, username, domain (adeeg lacag leh).

> **Digniin:** Qalabkan waxaa loogu talagalay in lagu baadho **xogtaada gaarka ah** (ama xogta lagaaga fasaxay). Ha isticmaalin si sharci-darro ah. Ma awooddo inay ku soo saarto xog ku jirta "dark web" iyadoo aan API lahayn, balse waxay kuu soo bandhigaysaa natiijooyin ku saleysan APIs-ka la aqoonsado.

---

## Soo Koobid

- Web app ku shaqeeya `http://127.0.0.1:5000`
- Hubi hal ama badan oo email/phone/username ah isla marka
- Natiijooyinka CSV ama JSON ku soo saar
- Fudud oo la farsamo

---

## Habilaha Hore

### 1. Ka hesho API Keys

#### HIBP API Key
1. Tag [haveibeenpwned.com/API/Key](https://haveibeenpwned.com/API/Key)
2. Samee akoon ama gal (sign in)
3. Soo iibso API key (bilaash, laakiin waxaa xaddidan yahay requests-ka maalin/hili)

#### DeHashed API Key (optionaal)
1. Tag [dehashed.com](https://www.dehashed.com/)
2. Samee akoon lacag-leh
3. Soo hesho **API Key** iyo **Email-kaaga DeHashed**

### 2. Ku shub (Install)

```bash
cd osint_breach_check
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Config samee

```bash
cp config.example.json config.json
nano config.json
```

Ku dar API keys-kaaga:

```json
{
  "HIBP_API_KEY": "your-hibp-api-key",
  "DEHASHED_EMAIL": "your-dehashed-account-email",
  "DEHASHED_API_KEY": "your-dehashed-api-key"
}
```

Haddii aadan haysan DeHashed, dhig sida:

```json
{
  "HIBP_API_KEY": "your-hibp-api-key",
  "DEHASHED_EMAIL": "",
  "DEHASHED_API_KEY": ""
}
```

### 4. Shagali (Run)

```bash
python app.py
```

Fur browser-kaaga: [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## Soo Koobid Muuqaalka

1. Geli email-kaaga/phone/username line kasta mid.
2. Marka ku xidhiidho **DeHashed** haddii aad leedahay API key.
3. Riix **Check Breaches**.
4. Fiiri natiijooyinka iyo soo saar CSV/JSON.

---

## Talooyin Ilaalinta Xogtaada

- Beddel password-kasta oo gaar u ah mid kasta oo website/app.
- Habee **2FA** meel kasta oo suurtagal ah (Google Authenticator, Authy, hardware key).
- Isticmaal **password manager** (Bitwarden, KeePassXC).
- Ha guuriin links ama attachments laga soo dirayo dad aan la aqoonin.
- Shirkadaha telefoonkaaga iyo email-kaaga u sheeg calls scam ah si ay uga hortagaan.

---

## Repoyinka Kale Ee Lagu Tijaabiyo

| Repo | Ujeeddo | Link |
|------|---------|------|
| `h8mail` | Email OSINT & breach hunting | https://github.com/khast3x/h8mail |
| `holehe` | Hubidda halka email-kaagu uu ku diiwaan gashan yahay | https://github.com/megadose/holehe |
| `sherlock` | Username raadinta baraha bulshada | https://github.com/sherlock-project/sherlock |
| `WhatsMyName` | Username enumeration database | https://github.com/WebBreacher/WhatsMyName |
| `trufflehog` | Raadinta sirta code-ka (keys, tokens) | https://github.com/trufflesecurity/trufflehog |

---

## License

MIT — isticmaal si sharci ahaan oo xogtaada gaarka ah ku baadhitaanka.
