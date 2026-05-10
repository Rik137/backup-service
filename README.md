Полная настройка автоматического backup сервера через WebDAV + systemd
Что получится в итоге

После настройки сервер будет:

автоматически создавать backup
сохранять:
nginx
wireguard
xray
firewall
сайты
ssh ключи
systemd конфиги
список пакетов
отправлять архив на WebDAV
автоматически запускаться через systemd timer
хранить только последние 7 backup
писать логи
1. Установка davfs2
sudo apt update
sudo apt install davfs2 -y

Во время установки может появиться вопрос:

Allow unprivileged users to mount WebDAV resources?

Выбрать:

Yes
2. Добавление пользователя в группу davfs2
sudo usermod -aG davfs2 $USER

Проверка:

id

В groups должна появиться:

davfs2

После этого желательно:

logout

и зайти снова.

3. Создание точки монтирования
sudo mkdir -p /mnt/webdav
4. Создание директории davfs2
mkdir -p ~/.davfs2
5. Создание файла secrets
touch ~/.davfs2/secrets
chmod 600 ~/.davfs2/secrets

Редактирование:

nano ~/.davfs2/secrets

Пример:

https://example.com/webdav USER PASSWORD
6. Настройка /etc/fstab

Открыть:

sudo nano /etc/fstab

Добавить строку:

https://example.com/webdav /mnt/webdav davfs rw,user,noauto 0 0
7. Перечитать systemd
sudo systemctl daemon-reload
8. Проверка mount.davfs

Проверить путь:

which mount.davfs

Обычно:

/usr/sbin/mount.davfs

Если есть ошибка:

mount.davfs: program is not setuid root

Исправить:

sudo chmod u+s /usr/sbin/mount.davfs
9. Монтирование WebDAV
mount /mnt/webdav

Проверка:

mount | grep webdav
10. Проверка записи
mkdir -p /mnt/webdav/backups

Тест:

echo "test" > /mnt/webdav/backups/test.txt
11. Создание backup скрипта

Создать:

nano ~/full_system_backup.sh
12. Полный backup скрипт
#!/bin/bash


set -e


DATE=$(date +%Y-%m-%d_%H-%M)
OUT="/tmp/full_backup_$DATE"
ARCHIVE="full_backup_$DATE.tar.gz"


mkdir -p "$OUT"


echo "[+] Collecting system configs..."


# NETWORK & SECURITY
cp -r /etc/ssh "$OUT/ssh" 2>/dev/null || true
cp -r /etc/netplan "$OUT/netplan" 2>/dev/null || true
cp -r /etc/hosts "$OUT/"
cp -r /etc/resolv.conf "$OUT/" 2>/dev/null || true


# FIREWALL
if command -v ufw >/dev/null; then
  ufw status verbose > "$OUT/ufw_rules.txt"
fi


if command -v iptables-save >/dev/null; then
  iptables-save > "$OUT/iptables.rules"
fi


if command -v nft >/dev/null; then
  nft list ruleset > "$OUT/nftables.rules"
fi


# SERVICES
cp -r /etc/nginx "$OUT/nginx" 2>/dev/null || true
cp -r /etc/wireguard "$OUT/wireguard" 2>/dev/null || true
cp -r /etc/xray "$OUT/xray" 2>/dev/null || true
cp -r /usr/local/etc/xray "$OUT/xray_alt" 2>/dev/null || true


# WEBSITES
cp -r /var/www "$OUT/www" 2>/dev/null || true


# SYSTEMD
cp -r /etc/systemd/system "$OUT/systemd"


# USER SSH KEYS
cp -r /home/rick/.ssh "$OUT/ssh_user" 2>/dev/null || true


# PACKAGES
dpkg --get-selections > "$OUT/packages.txt"


# CRON
crontab -l > "$OUT/cron_user.txt" 2>/dev/null || true


echo "[+] Creating archive..."


tar -czf /tmp/$ARCHIVE -C /tmp "$(basename $OUT)"


echo "[+] Uploading to WebDAV..."


BACKUP_DIR="/mnt/webdav/backups/system_backup"
mkdir -p "$BACKUP_DIR"


cp /tmp/$ARCHIVE "$BACKUP_DIR/"


echo "[+] Cleanup..."
rm -rf "$OUT"
rm -f "/tmp/$ARCHIVE"


echo "[✓] FULL SYSTEM BACKUP DONE: $ARCHIVE"


# keep last 7 backups only
find /mnt/webdav/backups/system_backup -name "full_backup_*.tar.gz" \
| sort -r \
| tail -n +8 \
| xargs -r rm -f
13. Права на скрипт
chmod +x ~/full_system_backup.sh
14. Тест backup вручную
sudo ~/full_system_backup.sh

Проверка:

ls -lh /mnt/webdav/backups/system_backup
15. Перенос скрипта в system path
sudo mv ~/full_system_backup.sh /usr/local/bin/full_system_backup.sh

Права:

sudo chmod 700 /usr/local/bin/full_system_backup.sh
16. Создание systemd service
sudo nano /etc/systemd/system/full-backup.service

Содержимое:

[Unit]
Description=Full System Backup to WebDAV
After=network-online.target


[Service]
Type=oneshot
User=root
ExecStart=/usr/local/bin/full_system_backup.sh
Restart=no


StandardOutput=append:/var/log/full-backup.log
StandardError=append:/var/log/full-backup.log
17. Создание systemd timer
sudo nano /etc/systemd/system/full-backup.timer

Содержимое:

[Unit]
Description=Run full backup every day


[Timer]
OnCalendar=*-*-* 03:00:00
Persistent=true


[Install]
WantedBy=timers.target
18. Перезагрузка systemd
sudo systemctl daemon-reload
19. Включение timer
sudo systemctl enable --now full-backup.timer
20. Проверка timer
systemctl list-timers | grep full-backup
21. Ручной запуск service
sudo systemctl start full-backup.service
22. Проверка логов

journalctl:

sudo journalctl -u full-backup.service -n 50

Отдельный лог:

sudo tail -f /var/log/full-backup.log
23. Удаление cron

Если раньше был cron:

crontab -e

Удалить:

0 3 * * * /home/rick/full_system_backup.sh >> /home/rick/backup.log 2>&1

Проверка:

crontab -l
Что входит в backup

Сохраняется:

/etc/nginx
/etc/wireguard
/etc/xray
/var/www
firewall rules
ssh keys
systemd configs
package list
network configs
cron configs
Что НЕ входит

Не сохраняется:

ядро Linux
bootloader
разделы диска
сама ОС как image

Это НЕ disk image backup.

Это reproducible infrastructure backup.

Восстановление сервера

На новой VPS:

1. Установить систему

Например Debian/Ubuntu.

2. Установить пакеты
apt update
apt install nginx wireguard
3. Скачать backup
4. Распаковать
tar -xzf full_backup.tar.gz
5. Вернуть конфиги
cp -r nginx /etc/
cp -r wireguard /etc/
cp -r www /var/
6. Восстановить firewall

iptables:

iptables-restore < iptables.rules

nftables:

nft -f nftables.rules
7. Восстановить пакеты
dpkg --set-selections < packages.txt
apt-get -y dselect-upgrade
8. Запустить сервисы
systemctl restart nginx
systemctl restart wg-quick@wg0
Рекомендации
Добавить позже
Шифрование backup

Например:

gpg -c archive.tar.gz
Проверка целостности
sha256sum
Проверка восстановления

Периодически тестировать restore на отдельной VPS.

Backup без проверки restore считается ненадёжным.

Итог

В результате получается:

автоматический backup сервера
хранение backup на WebDAV
systemd automation
disaster recovery схема
автоматическая очистка старых backup
сохранение критических сервисов и конфигов
