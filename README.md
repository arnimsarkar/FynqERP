<div align="center">
  <a href="https://github.com/arnimsarkar/FynqERP">
    <img src="./erpnext/public/images/fynqerp-logo.svg" alt="FynqERP" width="96" height="96" />
  </a>
  <h1>FynqERP</h1>
  <p><strong>Intelligent business operations, powered by FynqAi.</strong></p>
  <p>A modern ERP workspace for finance, inventory, manufacturing, people, assets, projects, and customer operations.</p>
</div>

<p align="center">
  <img src="./erpnext/public/images/fynqerp-hero.png" alt="FynqERP workspace preview" />
</p>

## About FynqERP

FynqERP brings everyday business workflows into one connected workspace. It is designed to help teams move from manual coordination to clear, data-driven operations.

### Core capabilities

- **Accounting and finance** — ledgers, invoicing, payments, taxes, budgeting, and financial reporting.
- **Sales and CRM** — customers, leads, opportunities, quotations, orders, and campaigns.
- **Buying and inventory** — suppliers, purchasing, warehouses, stock movements, batches, and serial numbers.
- **Manufacturing** — bills of materials, work orders, production planning, and subcontracting.
- **Assets and maintenance** — asset lifecycle, depreciation, repairs, and scheduled maintenance.
- **Projects and support** — projects, tasks, timesheets, issues, service levels, and customer support.
- **Quality and regional operations** — quality reviews, inspections, regional tax, and statutory workflows.

## Run locally with Docker

Prerequisites: Docker Desktop or Docker Engine with Compose, and Git.

```bash
git clone https://github.com/arnimsarkar/FynqERP.git
cd FynqERP
docker compose up -d --build
```

Wait for the `create-site` container to finish its initial setup, then open:

```text
http://localhost:8080
```

Local development credentials:

```text
Username: Administrator
Password: admin
```

Change these credentials before sharing the site or deploying it outside your local environment.

### Useful commands

```bash
# Check container status
docker compose ps

# Follow first-time site setup
docker compose logs -f create-site

# Stop while preserving the database and uploaded files
docker compose stop

# Start again
docker compose up -d
```

Do not use `docker compose down -v` unless you intentionally want to delete the local database and site volumes.

## Development

The application runs on the [Frappe Framework](https://github.com/frappe/frappe). The source uses the internal app/package name `erpnext`; that identifier is retained so Python imports, asset routes, DocType records, and installed-site references continue to work.

The main branding assets are:

- `erpnext/public/images/fynqerp-logo.svg` — product mark
- `erpnext/public/images/fynqerp-logo-full.svg` — horizontal product lockup
- `erpnext/public/images/fynqai-logo.svg` — FynqAi parent-brand lockup
- `erpnext/public/images/fynqerp-favicon.svg` — browser/app favicon
- `erpnext/public/images/fynqerp-hero.png` — product hero
- `erpnext/public/images/fynqerp-video-placeholder.jpg` — video thumbnail

## Production

For production, use a properly secured server or managed deployment with:

- HTTPS and a real domain name
- Strong, unique database and administrator credentials
- Database and file backups
- A reverse proxy and restrictive firewall rules
- Email delivery, monitoring, and a tested upgrade/restore process

The included Docker Compose configuration is intended for local development and team review.

## Brand

FynqERP is a FynqAi product. See [TRADEMARK_POLICY.md](TRADEMARK_POLICY.md) for brand-usage guidance.

## License

This project is licensed under the GNU General Public License v3. See [license.txt](license.txt).