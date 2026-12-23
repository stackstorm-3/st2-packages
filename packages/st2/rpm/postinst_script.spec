set -e

# Setup sudo configuration based on security mode
if [ -x /opt/stackstorm/st2/bin/st2-setup-sudo ]; then
  /opt/stackstorm/st2/bin/st2-setup-sudo || :
fi

# Fix file permissions for st2 user
chown -R st2:st2packs /opt/stackstorm/packs 2>/dev/null || :
chown -R st2:st2packs /opt/stackstorm/virtualenvs 2>/dev/null || :
chown -R st2:st2 /var/log/st2 2>/dev/null || :
chown -R st2:st2 /etc/st2 2>/dev/null || :
chmod 2775 /opt/stackstorm/packs 2>/dev/null || :
chmod 2775 /opt/stackstorm/virtualenvs 2>/dev/null || :

# make sure that our socket generators run
systemctl daemon-reload >/dev/null 2>&1 || true
