FROM frappe/erpnext:v16.63.0

USER frappe
WORKDIR /home/frappe/frappe-bench

# Remove the upstream app source inherited from the base image while preserving
# its preinstalled Node dependencies. The build context is then copied cleanly,
# so deleted legacy assets cannot survive in the final image.
RUN set -e; \
    rm -rf /tmp/fynq-node-modules; \
    mkdir -p /tmp/fynq-node-modules/banking /tmp/fynq-node-modules/islands; \
    if [ -d apps/erpnext/node_modules ]; then mv apps/erpnext/node_modules /tmp/fynq-node-modules/node_modules; fi; \
    if [ -d apps/erpnext/banking/node_modules ]; then mv apps/erpnext/banking/node_modules /tmp/fynq-node-modules/banking/node_modules; fi; \
    if [ -d apps/erpnext/islands/node_modules ]; then mv apps/erpnext/islands/node_modules /tmp/fynq-node-modules/islands/node_modules; fi; \
    rm -rf apps/erpnext; \
    mkdir -p apps/erpnext/banking apps/erpnext/islands; \
    if [ -d /tmp/fynq-node-modules/node_modules ]; then mv /tmp/fynq-node-modules/node_modules apps/erpnext/node_modules; fi; \
    if [ -d /tmp/fynq-node-modules/banking/node_modules ]; then mv /tmp/fynq-node-modules/banking/node_modules apps/erpnext/banking/node_modules; fi; \
    if [ -d /tmp/fynq-node-modules/islands/node_modules ]; then mv /tmp/fynq-node-modules/islands/node_modules apps/erpnext/islands/node_modules; fi; \
    rm -rf /tmp/fynq-node-modules

COPY --chown=frappe:0 . /home/frappe/frappe-bench/apps/erpnext

RUN rm -rf /home/frappe/frappe-bench/assets/erpnext && \
    python -c "import json; from pathlib import Path; paths=[Path('/home/frappe/frappe-bench/assets') / name for name in ('assets.json', 'assets-rtl.json')]; [p.write_text(json.dumps({k: v for k, v in json.loads(p.read_text()).items() if 'erpnext' not in k}, indent=4) + '\n') for p in paths if p.exists()]" && \
    ln -sfn /home/frappe/frappe-bench/apps/erpnext/node_modules apps/erpnext/erpnext/public/node_modules && \
    cd apps/erpnext && \
    (yarn install --frozen-lockfile || yarn install) && \
    cd /home/frappe/frappe-bench && \
    ln -sfn /home/frappe/frappe-bench/assets /home/frappe/frappe-bench/sites/assets && \
    bench build --app erpnext && \
    rm -f /home/frappe/frappe-bench/sites/assets && \
    chmod -R g=u /home/frappe/frappe-bench/assets

# Apply product branding after the asset build. This must be last so a later
# build cannot restore Frappe's compiled bundle or visible image files. The
# technical package and /assets/frappe paths remain intact.
RUN python apps/erpnext/docker/rebrand_frappe.py
