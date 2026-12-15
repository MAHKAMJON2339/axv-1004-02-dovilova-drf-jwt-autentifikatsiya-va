#!/usr/bin/env python
# Loyiha: DRF JWT Autentifikatsiya va Profil Boshqaruvi API
# Muallif: Dovilova Gulzoda Akrom qizi (1004-guruh, 10-sinf)
import os
import sys

def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == "__main__":
    main()
