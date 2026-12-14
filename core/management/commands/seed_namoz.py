from django.core.management.base import BaseCommand

from core.models import Prayer, Recitation
from core.prayer_data import PRAYERS, RECITATIONS


class Command(BaseCommand):
    help = "Namoz turlari va o'qishlarni bazaga qo'shadi yoki yangilaydi."

    def handle(self, *args, **options):
        p_created = p_updated = 0
        for item in PRAYERS:
            obj, created = Prayer.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "name": item["name"],
                    "category": item["category"],
                    "rakats": item.get("rakats", ""),
                    "time": item.get("time", ""),
                    "summary": item.get("summary", ""),
                    "body": item.get("body", ""),
                    "evidence": item.get("evidence", ""),
                    "order": item.get("order", 0),
                    "is_published": True,
                },
            )
            if created:
                p_created += 1
            else:
                p_updated += 1

        r_created = r_updated = 0
        for item in RECITATIONS:
            obj, created = Recitation.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "name": item["name"],
                    "arabic": item["arabic"],
                    "translit": item.get("translit", ""),
                    "meaning": item.get("meaning", ""),
                    "context": item.get("context", ""),
                    "order": item.get("order", 0),
                    "is_published": True,
                },
            )
            if created:
                r_created += 1
            else:
                r_updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Namozlar: {p_created} yangi, {p_updated} yangilandi. "
                f"O'qishlar: {r_created} yangi, {r_updated} yangilandi."
            )
        )
