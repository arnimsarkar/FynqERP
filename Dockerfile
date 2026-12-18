FROM frappe/erpnext:v16.63.0

USER frappe
WORKDIR /home/frappe/frappe-bench

# Overlay local FynqERP source onto apps/erpnext (node_modules is excluded by .dockerignore)
COPY --chown=frappe:0 . /home/frappe/frappe-bench/apps/erpnext

RUN ln -sfn /home/frappe/frappe-bench/apps/erpnext/node_modules apps/erpnext/erpnext/public/node_modules && \
    cd apps/erpnext && \
    (yarn install --frozen-lockfile || yarn install) && \
    cd /home/frappe/frappe-bench && \
    ln -sfn /home/frappe/frappe-bench/assets /home/frappe/frappe-bench/sites/assets && \
    bench build --app erpnext && \
    rm -f /home/frappe/frappe-bench/sites/assets && \
    chmod -R g=u /home/frappe/frappe-bench/assets
