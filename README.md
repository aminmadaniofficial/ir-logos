# ir-logos

> A curated, developer-friendly collection of **SVG** brand and service logos — with a special focus on **Iranian services** alongside popular global platforms.

---

## 📁 Repository Structure

```text
ir-logos/
├── logos/
│   ├── iran/
│   │   ├── banking-payment/        # Banks, PSPs, Shaparak, wallets (زرین‌پال، ملت، سامان...)
│   │   ├── ecommerce-marketplace/  # Online stores & marketplaces (دیجی‌کالا، ترب، دیوار، باسلام...)
│   │   ├── government-public/      # E-government & public services (دولت من، سجام، ثنا، پست...)
│   │   ├── media-streaming/        # Video, music & media (آپارات، فیلیمو، نماوا، طاقچه...)
│   │   ├── tech-cloud/             # Cloud, hosting & app stores (ابرآروان، پارس‌پک، کافه‌بازار...)
│   │   ├── telecom-isp/            # Mobile operators & ISPs (همراه اول، ایرانسل، شاتل...)
│   │   └── transport-delivery/     # Ride-hailing, travel & delivery (اسنپ، تپسی، علی‌بابا...)
│   └── global/
│       ├── ai-ml/                  # AI & ML platforms
│       ├── cloud-devops/           # Cloud providers & DevOps tools
│       ├── dev-tools/              # Developer tools & frameworks
│       ├── payment-fintech/        # Global payment & fintech services
│       └── social-media/           # Social & communication platforms
├── data/
│   ├── logos.json                  # Machine-readable registry of all logos
│   └── schema.json                 # JSON Schema for validating logos.json
├── scripts/
│   └── validate.py                 # Validates SVG files and logos.json metadata
├── CONTRIBUTING.md
└── LICENSE
```

---

## 🎨 Naming & Variant Convention

All logo filenames must use **lowercase `kebab-case`** and be placed inside their matching category directory:

| Variant | Filename Pattern | Description |
| :--- | :--- | :--- |
| Default (Color) | `<slug>.svg` | Primary full-color logo |
| Icon / Mark only | `<slug>-icon.svg` | Symbol without text |
| Wordmark only | `<slug>-wordmark.svg` | Text/logotype without symbol |
| Dark background | `<slug>-dark.svg` | Optimized for dark surfaces |
| Light background | `<slug>-light.svg` | Optimized for light surfaces |

Example:
```text
logos/iran/ecommerce-marketplace/
├── digikala.svg
├── digikala-icon.svg
└── digikala-wordmark.svg
```

---

## 🚀 Usage

You can reference any SVG directly via GitHub Raw or jsDelivr CDN:

```text
https://raw.githubusercontent.com/aminmadaniofficial/ir-logos/main/logos/<region>/<category>/<slug>.svg
```

Or via jsDelivr:

```text
https://cdn.jsdelivr.net/gh/aminmadaniofficial/ir-logos@main/logos/<region>/<category>/<slug>.svg
```

---

## 🤝 Contributing

Contributions are very welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a Pull Request, or open a [Logo Request](.github/ISSUE_TEMPLATE/logo-request.md) issue.

---

## ⚖️ Legal & Trademark Disclaimer

- The codebase, metadata, and scripts in this repository are licensed under the [MIT License](LICENSE).
- All brand names, logos, and trademarks are the property of their respective owners. Inclusion in this repository does not imply endorsement or affiliation. If you are a brand owner and would like your logo updated or removed, please open an issue.
