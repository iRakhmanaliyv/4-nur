from django.core.management.base import BaseCommand

from core.models import Story

STORIES = [
    {
        "slug": "odam-alayhissalom",
        "title": "Odam alayhissalom",
        "summary": "Yaratilish, farishtalarning sajdasi va Iblisning kibriga oid saboq.",
        "source": "Baqara 2:30-38; A'rof 7:11-18",
        "body": (
            "Alloh odamni yaratdi va farishtalarga unga sajda qilishni buyurdi. "
            "Farishtalar itoat qildi, Iblis esa rad etdi va kibrlandi.\n\n"
            "Iblisning xatosi ilmning kamligi emas, kibr edi: u o'zini ustun ko'rdi. "
            "Shu sababli u la'natlandi.\n\n"
            "Saboq: bilim kibrni oqlamaydi. Inson o'zini boshqalardan ustun qo'yishi "
            "bilan emas, itoat va tavoze bilan qadr topadi."
        ),
    },
    {
        "slug": "nuh-alayhissalom",
        "title": "Nuh alayhissalom va kema",
        "summary": "Uzoq da'vat, to'fon va yaqinlikning ojizligi haqida qissa.",
        "source": "Hud 11:25-48",
        "body": (
            "Nuh alayhissalom qavmini Allohga da'vat qildi. Ular masxara qildi, "
            "lekin u sabr bilan davom etdi.\n\n"
            "To'fon boshlandi. Uning o'g'li ham kemaga chiqishdan bosh tortdi va "
            "halok bo'ldi. Nuh alayhissalom o'g'li uchun duo qildi, ammo Alloh "
            "yaqinlik imon o'rnini bosmasligini aytdi.\n\n"
            "Saboq: nasab emas, imon va amal najot beradi. Sabr — da'vatning eng "
            "uzun qismi."
        ),
    },
    {
        "slug": "yusuf-alayhissalom",
        "title": "Yusuf alayhissalom",
        "summary": "Tushdan taxtgacha: sabr, iffat va kechirish qissasi.",
        "source": "Yusuf 12:1-101",
        "body": (
            "Yusuf alayhissalom bolaligida tush ko'rdi. Akalari uni quduqqa tashladi, "
            "keyin Misrga sotildi. U yerda iffatini saqladi va nohaq qamoqqa tushdi.\n\n"
            "Yillar o'tib u Misr xazinasiga mas'ul bo'ldi. Akalari uning oldiga keldi; "
            "u ularni kechirdi.\n\n"
            "Saboq: sabr va iffat yo'qolmaydi. Kechirish — kuchning belgisi, "
            "qasosning emas."
        ),
    },
    {
        "slug": "muso-va-xizr",
        "title": "Muso va Xizr",
        "summary": "Bilim, sabr va ko'rinmagan hikmat haqida.",
        "source": "Kahf 18:60-82",
        "body": (
            "Muso alayhissalom Xizr bilan yo'lga chiqdi va undan ilm o'rganmoqchi bo'ldi. "
            "Xizr uni sabr qilishga shart qildi.\n\n"
            "Yo'lda kemani teshib qo'ydi, bolani o'ldirdi, devorni tikladi. Muso har "
            "safar sabrsizlik qildi. Oxirida har bir ishning hikmati ochildi.\n\n"
            "Saboq: har voqeaning ortida biz bilmagan hikmat bo'lishi mumkin. "
            "Bilim — sabr bilan birga keladi."
        ),
    },
    {
        "slug": "manna-va-salvo",
        "title": "Manna va salvo",
        "summary": "Har kunlik rizq, shukr va ortiqcha to'plash haqida saboq.",
        "source": "Baqara 2:57; A'rof 7:160; Chiqish 16",
        "body": (
            "Isroil o'g'illari sahroda qolganda Alloh ularga osmondan manna va salvo "
            "tushirdi. Ular har kuni yig'ishga buyurildi.\n\n"
            "Ba'zilar ertaga qoldirdi; qoldirilgan rizq buzildi. Shanba oldidan esa "
            "ikki barobar yig'ishga ruxsat berildi.\n\n"
            "Saboq: rizq har kun keladi. Shukr va me'yor — barakaning kaliti; "
            "ochko'zlik esa buzilishga olib keladi."
        ),
    },
    {
        "slug": "ibrohim-alayhissalom",
        "title": "Ibrohim alayhissalom",
        "summary": "Tavhid, otash va taslim bo'lish qissasi.",
        "source": "Anbiyo 21:51-70; Saffat 37:99-113",
        "body": (
            "Ibrohim alayhissalom otasini va qavmini butlarga sig'inishdan "
            "qaytarishga chaqirdi. Ular uni otashga tashladilar; Alloh otashni "
            "sovuq va salomat qildi.\n\n"
            "Keyin u o'g'li Ismoilni qurbonlikka buyurilganda taslim bo'ldi; "
            "Alloh unga katta qurbonlik fido qildi.\n\n"
            "Saboq: tavhid barcha qo'rquvdan ustun. Taslim bo'lish — Allohning "
            "hukmiga ishonch, ojizlik emas."
        ),
    },
    {
        "slug": "yunus-alayhissalom",
        "title": "Yunus alayhissalom",
        "summary": "Baliq qornida tavba va najot.",
        "source": "Saffat 37:139-148; Anbiyo 21:87-88",
        "body": (
            "Yunus alayhissalom qavmini tark etib, kema bilan yo'lga chiqdi. "
            "Keyin u baliqqa yutildi. Qorong'ida Allohga tavba qilib duo qildi: "
            "«Sendan boshqa iloh yo'q; Sen poksan; men zolimlardan bo'ldim».\n\n"
            "Alloh unga najot berdi va uni qavmiga qaytardi.\n\n"
            "Saboq: tavba qorong'ida ham eshik ochadi. Qochish emas, qaytish "
            "najotga olib boradi."
        ),
    },
    {
        "slug": "ayyoub-alayhissalom",
        "title": "Ayyoub alayhissalom",
        "summary": "Sabr, kasallik va shifo haqida.",
        "source": "Anbiyo 21:83-84; Sad 38:41-44",
        "body": (
            "Ayyoub alayhissalom moli va sog'lig'idan ayrildi, lekin shukr va "
            "sabrni tashlamadi. U Allohga: «Menga zarar yetdi, Sen rahmlilarning "
            "rahmlisisan» deb duo qildi.\n\n"
            "Alloh unga shifo, oila va baraka qaytardi.\n\n"
            "Saboq: sabr — shikoyat emas, Allohga murojaat. Sinovdan keyin "
            "kenglik keladi."
        ),
    },
    {
        "slug": "maryam-alayhassalom",
        "title": "Maryam alayhassalom",
        "summary": "Iffat, sabr va Iso alayhissalomning tug'ilishi.",
        "source": "Maryam 19:16-36; Ali Imron 3:42-47",
        "body": (
            "Maryam pok va ibodatli ayol edi. Unga Ruh paydo bo'ldi va Iso "
            "alayhissalomning tug'ilishi haqida xabar berdi. U hayratda qoldi, "
            "lekin Allohning amriga taslim bo'ldi.\n\n"
            "Odamlar uni ayblaganda, chaqaloq gapirdi va haqiqatni aytdi.\n\n"
            "Saboq: iffatni saqlash va Allohga tavakkal qilish — eng katta "
            "himoya."
        ),
    },
    {
        "slug": "sulaymon-alayhissalom",
        "title": "Sulaymon alayhissalom",
        "summary": "Hikmat, shukr va adolat bilan hukm qilish.",
        "source": "Naml 27:15-44; Sad 38:30-40",
        "body": (
            "Sulaymon alayhissalomga hikmat, mulk va jinlar ustidan hukm "
            "berildi. U shukr qildi va o'zini Allohning bandasi deb bildi.\n\n"
            "Malika Bilqis bilan hikmat va muloyimlik bilan gaplashdi; kuchini "
            "adolat uchun ishlatdi.\n\n"
            "Saboq: kuch va boylik — sinov. Shukr va adolat ularni boshqaradi."
        ),
    },
]


class Command(BaseCommand):
    help = "Boshlang'ich qissalarni bazaga qo'shadi."

    def handle(self, *args, **options):
        created = 0
        updated = 0
        for item in STORIES:
            obj, is_created = Story.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "title": item["title"],
                    "summary": item["summary"],
                    "body": item["body"],
                    "source": item["source"],
                    "is_published": True,
                },
            )
            if is_created:
                created += 1
            else:
                updated += 1
        self.stdout.write(
            self.style.SUCCESS(f"Qissalar: {created} yangi, {updated} yangilandi.")
        )
