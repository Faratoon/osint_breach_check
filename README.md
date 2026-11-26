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

## 🖥️ CLI Dashboard: Ku qor natiijooyinka HIBP-ga gacanta

Haddii aadan haysan HIBP API key (lacag-bixin), waxaad isticmaali kartaa bogga kale ee tool-ka:

```bash
python manual_checker.py
```

Waxay kuu ogolaanaysaa inaad:
- Gashato natiijooyinka ka yimid [haveibeenpwned.com](https://haveibeenpwned.com).
- Ku darto email/phone/username kasta.
- Soo saarto report **CSV** + **JSON** oo nadiif ah.

Tusaale isticmaalka:
1. Tag [haveibeenpwned.com](https://haveibeenpwned.com).
2. Ku qor email-kaaga/phone-kaaga.
3. Ula jeedso natiijooyinka (magaca breach-ka, domain, taariikhda, xogta la qabsaday).
4. Ku qor `manual_checker.py` marka kuu weyddiiyey.
5. Waa la soo saari doonaa `manual_breach_report.csv` iyo `manual_breach_report.json`.

---

## 🕵️ OSINT Tools: holehe + sherlock

Qalabkan waxaa loogu talagalay **research & self-checking** sharci ahaan. Ha isticmaalin si sharci-darro ah.

### holehe — Email registration lookup

Hubi halka email-kaagu uu ku diiwaan gashan yahay (120+ site):

```bash
cd tools
# haddii aan la soo celin
source ../venv/bin/activate
holehe suxufi34@gmail.com
```

Calaamado:
- `[+]` Email waa la isticmaalay.
- `[-]` Email ma jiro.
- `[x]` Rate limit ama ma aqoonsan.

### sherlock — Username lookup across social networks

First, install if not already done:

```bash
git clone --depth 1 https://github.com/sherlock-project/sherlock.git tools/sherlock
source venv/bin/activate
cd tools/sherlock
pip install poetry-core
pip install -e .
```

Ka dib:

```bash
source venv/bin/activate
sherlock your_username --print-found --no-color
```

Si uu natiijooyinka ugu soo saaro file:

```bash
sherlock your_username --output reports/
```

### Run all tools quickly (Linux/macOS)

```bash
chmod +x run_tools.sh
./run_tools.sh your_email@example.com your_username
```

---

## ⚠️ Xusuusin Muhiim ah

- **HIBP API** wuxuu u baahan yahay key (lacag-bixin), sidaas dartood app-ka ugu weyn ee shidan yahaa wuxuu u baahan yahay inaad key adigaa hesho.
- Fadlan ha isticmaalin qalabkan kuwa kale oo aan la idmin si sharci-darro ah.
- `config.json` ma galo GitHub thanks to `.gitignore`.

---

## 📬 Meelaha Naga Heli Karto

Halkaan waxaad naga heli kartaa macluumaad dheeraad ah, waxbarasho, iyo update-yo:

<p align="center">
  <a href="https://chat.whatsapp.com/your-group-link" target="_blank">
    <img src="https://img.shields.io/badge/WhatsApp-Join%20Group-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp Group">
  </a>
  <a href="https://t.me/your-telegram-channel" target="_blank">
    <img src="https://img.shields.io/badge/Telegram-Join%20Channel-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram Channel">
  </a>
  <a href="https://t.me/your-free-ai-channel" target="_blank">
    <img src="https://img.shields.io/badge/Free%20AI-Join%20Channel-FF6F61?style=for-the-badge&logo=telegram&logoColor=white" alt="Free AI Channel">
  </a>
  <a href="https://youtube.com/@your-channel" target="_blank">
    <img src="https://img.shields.io/badge/YouTube-Subscribe-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube Channel">
  </a>
  <a href="https://facebook.com/your-page" target="_blank">
    <img src="https://img.shields.io/badge/Facebook-Soomaali%20Podcast-1877F2?style=for-the-badge&logo=facebook&logoColor=white" alt="Facebook Soomaali Podcast">
  </a>
</p>

### 🎓 Fasalada WhatsApp-ka — Quiz iyo Waxbarasho

<p align="center">
  <a href="https://chat.whatsapp.com/your-ai-chatbot-group" target="_blank">
    <img src="https://img.shields.io/badge/🤖%20AI%20Chatbot%20Learning-Ku%20biir-8A2BE2?style=for-the-badge" alt="AI Chatbot Learning">
  </a>
  <a href="https://chat.whatsapp.com/your-ai-video-editing-group" target="_blank">
    <img src="https://img.shields.io/badge/🎥%20AI%20Video%20Editing-Ku%20biir-FF1493?style=for-the-badge" alt="AI Video Editing">
  </a>
  <a href="https://chat.whatsapp.com/your-ai-automation-group" target="_blank">
    <img src="https://img.shields.io/badge/🛠%20AI%20Automation%20in%20General-Ku%20biir-FFA500?style=for-the-badge" alt="AI Automation">
  </a>
</p>

### 🌐 Profile Guud ee Author

<p align="center">
  <a href="https://linktr.ee/your-profile" target="_blank">
    <img src="https://img.shields.io/badge/🌍%20Profile%20Guud-Booqo-000000?style=for-the-badge&logo=linktree&logoColor=white" alt="Profile Guud">
  </a>
</p>

> 💡 **Talo:** Meesha ku qoran `your-group-link`, `your-channel`, iyo URL-yada kale waa placeholders. Ku beddel links-kaaga dhabta ah.

---

## License

MIT — isticmaal si sharci ahaan oo xogtaada gaarka ah ku baadhitaanka.

---

<div align="center">

**AI iyo tech af-Soomaali — bilaash.**

<a href="https://www.youtube.com/channel/UC7OY_kBXf3Xr8aDZoc6tXZQ"><img alt="YouTube — ISBAR AI Af-Soomaali" src="https://img.shields.io/badge/YouTube-ISBAR%20AI%20Af--Soomaali-FF0000?style=flat-square&logo=youtube&logoColor=white"></a>
<a href="https://somalilibrary.substack.com"><img alt="Substack — Somali Library" src="https://img.shields.io/badge/Substack-Somali%20Library-FF6719?style=flat-square&logo=substack&logoColor=white"></a>
<a href="https://github.com/Faratoon"><img alt="GitHub — Faratoon" src="https://img.shields.io/badge/GitHub-Faratoon-181717?style=flat-square&logo=github&logoColor=white"></a>

</div>
