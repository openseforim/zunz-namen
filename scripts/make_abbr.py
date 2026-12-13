import sys, re, os, json, unicodedata
sys.stdout.reconfigure(encoding="utf-8")

SRC = r"D:\Claude\judaica\openseforim-scans\kaggle\hebpass\namen"
OUT = r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\zunz-namen\data\abbreviations.json"

# ---------- build text with page offsets ----------
pages = []
for n in range(11, 138):
    fn = f"p{n:04d}.txt"
    with open(os.path.join(SRC, fn), encoding="utf-8") as f:
        lines = unicodedata.normalize("NFC", f.read()).split("\n")
    while lines and not lines[-1].strip():
        lines.pop()
    if lines and re.fullmatch(r"[\s—–\-]*\d+[\s—–\-]*", lines[0]):
        lines = lines[1:]
    if lines and re.fullmatch(r"\d+\s?\*?", lines[-1].strip()):
        lines = lines[:-1]
    pages.append((fn[:-4], lines))

text = ""
starts = []
for name, lines in pages:
    starts.append((len(text), name))
    for ln in lines:
        ln = ln.rstrip()
        if ln.endswith("¬") or (ln.endswith("-") and len(ln) > 1 and ln[-2].isalpha()):
            text += ln[:-1]
        else:
            text += ln + " "

def page_of(pos):
    p = starts[0][1]
    for s, name in starts:
        if s <= pos:
            p = name
        else:
            break
    return p

def stat(rx):
    ms = list(re.finditer(rx, text))
    if not ms:
        return 0, None
    return len(ms), page_of(ms[0].start())

E = []
def add(group, zunz, en, full, basis, rx, variants=None):
    E.append(dict(group=group, zunz=zunz, en=en, full=full, basis=basis, rx=rx, variants=variants or []))

# ---------- BIBLE ----------
B = "bible"
add(B, "Esra", "Ezra", "Book of Ezra", "certain", r"\bEsra \d")
add(B, "Nehem.", "Neh", "Book of Nehemiah", "certain", r"\bNehem\. ?\d")
add(B, "1 Chron.", "1 Chr", "First Book of Chronicles", "certain", r"\b1 Chron\.")
add(B, "2 Chron.", "2 Chr", "Second Book of Chronicles", "certain", r"\b2 Chron\.")
add(B, "Hag.", "Hag", "Book of Haggai", "certain", r"\bHag\. \d")
add(B, "Genes.", "Gen", "Book of Genesis", "certain", r"\bGenes\. \d")
add(B, "Exod.", "Exod", "Book of Exodus", "certain", r"\bExod\. \d")
add(B, "Num.", "Num", "Book of Numbers", "certain", r"\bNum\. ?\d")
add(B, "Zach.", "Zech", "Book of Zechariah", "certain", r"\bZach\. \d")
add(B, "2 Kön.", "2 Kgs", "Second Book of Kings", "certain", r"\b2 Kön\.")
add(B, "Kohel.", "Eccl", "Ecclesiastes (Kohelet)", "certain", r"\bKohel\. \d")
add(B, "Dan.", "Dan", "Book of Daniel", "certain", r"\bDan\. \d")
add(B, "Esther", "Esth", "Book of Esther", "certain", r"\bEsther \d")
add(B, "Amos", "Amos", "Book of Amos (cited once, in its Targum: 'Targum Amos 6, 1')", "certain", r"\bAmos \d")
add(B, "1 Makk.", "1 Macc", "First Book of Maccabees", "certain", r"\b1 Makk\.")
add(B, "2 Makk.", "2 Macc", "Second Book of Maccabees", "certain", r"\b2 Makk\.")
add(B, "Matth.", "Matt", "Gospel of Matthew", "certain", r"\bMatth\. \d")
add(B, "Marc.", "Mark", "Gospel of Mark", "certain", r"\bMarc\. \d")
add(B, "Luc.", "Luke", "Gospel of Luke", "certain", r"\bLuc\. \d")
add(B, "Johann.", "John", "Gospel of John", "certain", r"\bJohann\. \d")
add(B, "Apost.", "Acts", "Acts of the Apostles (Apostelgeschichte)", "certain", r"\bApost(?:elg)?\. ?\d", ["Apostelg."])
add(B, "Coloss.", "Col", "Epistle to the Colossians", "certain", r"\bColoss\. \d")
add(B, "LXX", "LXX", "Septuagint (Greek translation of the Bible), cited for the Greek form of a name", "certain", r"\bLXX")

# ---------- RABBINIC ----------
R = "rabbinic"
add(R, "Mischna", "Mishnah", "Mishnah, cited by tractate, chapter and paragraph (e.g. 'Mischna Schekalim 5, 1')", "certain", r"\bMis[c]?hna\b", ["Mishna"])
add(R, "Tosefta", "Tosefta", "Tosefta, cited by tractate and chapter", "certain", r"\bTosefta\b")
add(R, "Gemara", "Gemara", "Gemara (the Talmud as distinct from the Mishnah); 'beide Gemara's' = Babylonian and Jerusalem Talmud. The Babylonian Talmud is otherwise cited by tractate name alone with folio and side (e.g. 'Sabbat f. 62 b')", "certain", r"\bGemara")
add(R, "Mechilta", "*Mekhilta*", "Mekhilta de-Rabbi Ishmael (tannaitic midrash on Exodus), cited by portion (Bo, Beschallach, Mischpatim) and section or folio", "certain", r"\bMechilta")
add(R, "Sifra", "*Sifra*", "Sifra (tannaitic midrash on Leviticus), cited by portion (Emor, Bechukotai, Mezora) and column", "certain", r"\bSifra\b")
add(R, "Sifre", "*Sifrei*", "Sifrei (tannaitic midrash on Numbers and Deuteronomy), cited by portion (Haasinu)", "certain", r"\bSifre\b")
add(R, "Bereschit rabba", "*Bereshit Rabbah*", "Bereshit Rabbah (Genesis Rabbah), cited by chapter (c.) and folio of the edition Zunz used (not stated)", "certain", r"Bereschit rabba")
add(R, "Vajikra rabba", "*Vayikra Rabbah*", "Vayikra Rabbah (Leviticus Rabbah), cited by chapter (c.) and folio of the edition Zunz used (not stated)", "certain", r"Vajikra rabba")
add(R, "Schemot rabba", "*Shemot Rabbah*", "Shemot Rabbah (Exodus Rabbah), cited by chapter and folio", "certain", r"Schemot rabba")
add(R, "Bamidbar rabba", "*Bemidbar Rabbah*", "Bemidbar Rabbah (Numbers Rabbah), cited by chapter and folio", "certain", r"Bamidbar rabba")
add(R, "Midrasch Cant.", "*Shir ha-Shirim Rabbah*", "Midrash on the Song of Songs (Shir ha-Shirim Rabbah), cited by folio", "certain", r"Midrasch Cant\.")
add(R, "Midrasch Thren.", "*Eikhah Rabbah*", "Midrash on Lamentations (Eikhah Rabbah), cited by folio", "certain", r"Midrasch Thren\.")
add(R, "Midrasch Kohelet", "*Kohelet Rabbah*", "Midrash on Ecclesiastes (Kohelet Rabbah), cited by folio", "certain", r"Midrasch Kohelet")
add(R, "Midrasch Megillot", "*Midrash Megillot*", "the midrashim on the Five Scrolls (Song of Songs, Ruth, Lamentations, Ecclesiastes, Esther Rabbah), named as a source group", "certain", r"Midrasch Megillot")
add(R, "Pesikta", "*Pesikta*", "Pesikta (de-Rav Kahana / Rabbati), cited by portion or through the Yalkut ('Pesikta bei Jalkut')", "probable", r"\bPesikta")
add(R, "Tanchuma", "*Tanḥuma*", "Midrash Tanḥuma, cited by portion (Balak) and folio", "certain", r"\bTanchuma\b")
add(R, "Jalkut", "*Yalkut*", "Yalkut Shimoni (13th-century midrashic anthology), cited by book and section number or folio", "certain", r"\bJalkut\b")
add(R, "Megillat Taanit", "*Megillat Ta'anit*", "Megillat Ta'anit (the Scroll of Fasts) with its scholion", "certain", r"Megillat Taanit")
add(R, "Derech erez", "*Derekh Erets*", "Minor tractate Derekh Erets, cited by chapter", "certain", r"Derech erez")
add(R, "Semachot", "*Semaḥot*", "Minor tractate Semaḥot (Evel Rabbati), cited by chapter", "certain", r"\bSe-?machot")
add(R, "Perek Schira", "*Perek Shirah*", "Perek Shirah (early medieval hymn of creation)", "certain", r"Perek Schira")
add(R, "Targum", "Targum", "Targum (Aramaic translation of the Bible): 'Targum Amos 6, 1' = Targum Jonathan on the Prophets", "certain", r"\bTargum\b")

TRACT = [
 ("Abot", ["Aboth"], "Avot", "Nezikin", r"\bAboth?\b"),
 ("Aboda sara", [], "Avodah Zarah", "Nezikin", r"Aboda sara"),
 ("Arachin", [], "Arakhin", "Kodashim", r"\bArachin"),
 ("Baba batra", ["Baba bathra"], "Bava Batra", "Nezikin", r"Baba bat?hra|Baba batra"),
 ("Baba kama", [], "Bava Kamma", "Nezikin", r"Baba kama"),
 ("Baba mezia", [], "Bava Metsi'a", "Nezikin", r"Baba mezia"),
 ("Bechorot", [], "Bekhorot", "Kodashim", r"\bBechorot"),
 ("Berachot", ["Berachoth"], "Berakhot", "Zera'im", r"\bBerachoth?\b"),
 ("Beza", [], "Betsah", "Mo'ed", r"\bBeza\b"),
 ("Biccurim", [], "Bikkurim", "Zera'im", r"\bBiccurim"),
 ("Chagiga", [], "Ḥagigah", "Mo'ed", r"\bChagiga"),
 ("Challa", [], "Ḥallah", "Zera'im", r"\bChalla\b"),
 ("Chullin", [], "Ḥullin", "Kodashim", r"\bChullin"),
 ("Demai", [], "Demai", "Zera'im", r"\bDemai\b"),
 ("Edujot", [], "Eduyyot", "Nezikin", r"\bEdujot"),
 ("Erubin", [], "Eruvin", "Mo'ed", r"\bErubin"),
 ("Gittin", [], "Gittin", "Nashim", r"\bGittin\b"),
 ("Horajot", [], "Horayot", "Nezikin", r"\bHorajot"),
 ("Jadajim", [], "Yadayim", "Tohorot", r"\bJadajim"),
 ("Jebamot", ["Jebamoth"], "Yevamot", "Nashim", r"\bJebamoth?\b"),
 ("Joma", [], "Yoma", "Mo'ed", r"\bJoma\b"),
 ("Kelim", [], "Kelim", "Tohorot", r"\bKelim\b"),
 ("Ketubot", [], "Ketubbot", "Nashim", r"\bKetubot"),
 ("Kidduschin", [], "Kiddushin", "Nashim", r"\bKidduschin"),
 ("Kilajim", [], "Kilayim", "Zera'im", r"\bKilajim"),
 ("Maaserot", [], "Ma'aserot", "Zera'im", r"\bMaaserot"),
 ("Machschirin", [], "Makhshirin", "Tohorot", r"\bMachschirin"),
 ("Maccot", ["Makkot"], "Makkot", "Nezikin", r"\bMa(?:cc|kk)ot\b"),
 ("Megilla", [], "Megillah", "Mo'ed", r"\bMegilla\b"),
 ("Menachot", [], "Menaḥot", "Kodashim", r"\bMe-?nachot"),
 ("Moed katon", [], "Mo'ed Katan", "Mo'ed", r"\bMoed katon"),
 ("Nasir", [], "Nazir", "Nashim", r"\bNasir\b"),
 ("Nidda", [], "Niddah", "Tohorot", r"\bNidda\b"),
 ("Para", [], "Parah", "Tohorot", r"\bPara \d"),
 ("Pea", [], "Pe'ah", "Zera'im", r"\bPea \d"),
 ("Pesachim", [], "Pesaḥim", "Mo'ed", r"\bPe-?sachim"),
 ("Rosch-haschana", ["Rosch-ha-schana"], "Rosh ha-Shanah", "Mo'ed", r"Rosch-?\s?ha-?\s?schana"),
 ("Sabbat", ["Sabb."], "Shabbat", "Mo'ed", r"\bSabb(?:at\b|\.)"),
 ("Sanhedrin", [], "Sanhedrin", "Nezikin", r"\bSanhedrin"),
 ("Schebiit", [], "Shevi'it", "Zera'im", r"\bSchebiit"),
 ("Schekalim", [], "Shekalim", "Mo'ed", r"\bSchekalim"),
 ("Sebachim", [], "Zevaḥim", "Kodashim", r"\bSebachim"),
 ("Sota", [], "Sotah", "Nashim", r"\bSota\b"),
 ("Succa", [], "Sukkah", "Mo'ed", r"\bSucca\b"),
 ("Taanit", [], "Ta'anit", "Mo'ed", r"(?<!Megillat )\bTaanit\b"),
 ("Temura", [], "Temurah", "Kodashim", r"\bTemura\b"),
 ("Terumot", ["Therumot"], "Terumot", "Zera'im", r"\bTh?erumot"),
]
for z, v, en, order, rx in TRACT:
    full = (f"Tractate {en} (order {order}). Bare name + folio and side (f. 62 b) = Babylonian Talmud; "
            f"'Mischna' + chapter, paragraph = Mishnah; 'jerus.' + chapter, halakhah = Jerusalem Talmud; also Tosefta")
    if z == "Abot":
        full = "Tractate Avot (Pirkei Avot, order Nezikin), cited by chapter and mishnah"
    if z in ("Kelim", "Machschirin", "Jadajim", "Para", "Edujot", "Temura", "Kilajim", "Challa", "Horajot", "Maaserot", "Demai", "Pea", "Schebiit", "Biccurim", "Terumot"):
        full = (f"Tractate {en} (order {order}); this tractate has no Babylonian Gemara (except where cited by folio), so references are to the Mishnah, "
                f"the Tosefta or (with 'jerus.') the Jerusalem Talmud") if z not in ("Edujot", "Temura", "Horajot") else full
    add(R, z, en, full, "certain", rx, v)

# ---------- ANCIENT ----------
A = "ancient"
add(A, "Jos. Arch.", "Josephus, *Ant.*", "Flavius Josephus (37-c. 100), Jewish Antiquities (Antiquitates Judaicae), cited by book, chapter, section; often continued with 'ib.'", "certain", r"\bArch[.,]", ["Joseph. Arch.", "Arch."])
add(A, "Jos. bell.", "Josephus, *J.W.*", "Flavius Josephus, The Jewish War (De bello Judaico), cited by book, chapter, section", "certain", r"\bbell[.,]", ["bell."])
add(A, "Jos. vita", "Josephus, *Life*", "Flavius Josephus, Life (Vita), cited by chapter", "certain", r"\bvit[aà] (?:c\.|\d)", ["vita c."])
add(A, "Aristeas", "Aristeas", "Letter of Aristeas (Greek, 2nd century BCE), source of Jewish names in Ptolemaic Egypt", "certain", r"\bAristeas\b")
add(A, "Philo", "Philo", "Philo of Alexandria (c. 20 BCE-c. 50 CE); 'Philo leg. ad Cajum' = Legatio ad Gaium", "certain", r"Philo leg")
add(A, "Beren. Inschrift", "Berenice inscription", "Greek inscription of the Jewish community of Berenice in Cyrenaica (1st century BCE, CIG 5361), printed among others by Wesseling, De Judaeorum archontibus, pp. 4-7", "certain", r"Beren(?:icesche|[.,]?) ?Inschrift|\(Beren,", ["Berenicesche Inschrift"])
add(A, "Horaz", "Horace", "Horace (65-8 BCE): Odes (od.), Epistles (ep.), Satires (Sat.)", "certain", r"\bHoraz")
add(A, "Dio Cassius", "Dio Cassius", "Cassius Dio (c. 155-c. 235), Roman History, cited by book and chapter", "certain", r"Dio Cassius")
add(A, "Suidas", "Suda", "The Suda (Byzantine lexicon, 10th century; then ascribed to 'Suidas'), cited s. v.", "certain", r"\bSuidas")
add(A, "Euseb. hist. eccl.", "Eusebius, *Hist. eccl.*", "Eusebius of Caesarea (c. 260-339), Historia ecclesiastica", "certain", r"Euseb\.")
add(A, "Martial", "Martial", "Martial (c. 40-c. 104), Epigrams, cited by book and number", "certain", r"\bMartial\b")
add(A, "Hieron. adv. Rufin.", "Jerome, *Adv. Rufin.*", "Jerome, Apologia adversus Rufinum, in Erasmus' edition of Jerome's works (ed. Erasm. t. 2)", "certain", r"Hieron\.")
add(A, "Juliani epist.", "Julian, *Ep.*", "Emperor Julian (331-363), Letters (Letter 25 to the Jews, naming the patriarch 'Julus' = Hillel)", "certain", r"Juliani epist")
add(A, "Photius biblioth.", "Photius, *Bibl.*", "Photius (c. 810-893), Bibliotheca (Myriobiblon), cited by codex (c.) or page", "certain", r"\bPhotius")
add(A, "Socrates", "Socrates, *Hist. eccl.*", "Socrates Scholasticus (5th century), Historia ecclesiastica, cited by book and chapter (7, 38)", "certain", r"Socrates \d")
add(A, "Gregor I.", "Gregory I, *Ep.*", "Pope Gregory the Great (c. 540-604), Letters (Registrum epistolarum), cited by book and letter; 'opp. t. 2' = vol. 2 of his collected works (Benedictine ed., Paris 1705)", "certain", r"Gregor I\.")
add(A, "Gregor. Turon. hist.", "Gregory of Tours, *Hist.*", "Gregory of Tours (538-594), Historia Francorum, cited by book and chapter", "certain", r"Gregor\. Turon")
add(A, "Fortunati vita S. Germani", "Fortunatus, *Life of St Germanus*", "Venantius Fortunatus (c. 530-c. 600), Vita S. Germani episcopi Parisiensis; 'Fortunatus l. l.' refers back to it", "certain", r"Fortunat", ["Fortunatus l. l."])
add(A, "Hincmar ep.", "Hincmar, *Ep.*", "Hincmar of Reims (c. 806-882), Letters (a 9th-century author, grouped here with the patristic sources)", "certain", r"Hincmar")
add(A, "Tacitus Germania", "Tacitus, *Germ.*", "Tacitus (c. 56-c. 120), Germania, cited by chapter", "certain", r"Tacitus")
add(A, "Virgil", "Virgil", "Virgil (70-19 BCE), Aeneid (Anna, Dido's sister), mentioned for the name Anna", "certain", r"Virgil")
add(A, "Ebedjesu", "Ebedjesu", "Abdisho bar Brikha (Ebedjesu) of Nisibis (d. 1318), Syriac catalogue of ecclesiastical writers; the page numbers probably refer to the Latin edition of Abraham Ecchellensis (Rome 1653) or to Assemani, Bibliotheca orientalis III/1 (Rome 1725)", "probable", r"Ebedjesu")
add(A, "vita Epiphanii", "*Life of Epiphanius*", "Vita Epiphanii (Greek life of Epiphanius of Salamis, 4th century, ascribed to his disciples)", "certain", r"vita Epiphanii")
add(A, "Rufin", "Rufinus", "Tyrannius Rufinus (c. 345-411), here his Latin translation of Josephus, The Jewish War (form 'Amphikalus')", "probable", r"Rufin:")

# ---------- RESPONSA / HEBREW BOOKS ----------
H = "responsa"
add(H, "Mos. Minz", "Moses Minz", "R. Moses Minz (Maharam Mintz, c. 1415-after 1480, Germany), Responsa (She'elot u-Teshuvot Maharam Mintz, Cracow 1617); cited by number of the responsum (N.) or by folio (f.)", "certain", r"\b(?:Mos\.|M\.) ?Minz", ["M. Minz"])
add(H, "Jac. Weil", "Jacob Weil", "R. Jacob Weil (d. c. 1456, Germany), Responsa (She'elot u-Teshuvot Mahari Weil, Venice 1523), with his Dinim ve-Halakhot ('Dinim §.'); cited by number of the responsum", "certain", r"\b(?:Jac\.|J\.),? ?Weil", ["J. Weil"])
add(H, "Jac. Levi", "Jacob Levi (Maharil)", "R. Jacob b. Moses Moellin ha-Levi (Maharil, c. 1365-1427, Mainz), Responsa (She'elot u-Teshuvot Maharil, Venice 1549); cited by number. Zunz lists 'Jacob Levi' among the responsa and 'Maharil' (the book of customs) apart", "probable", r"\b(?:Jac\.|J\.) ?Lev(?:i\b|\.)", ["J. Levi", "Jac. Lev."])
add(H, "Maharil", "*Sefer Maharil*", "Sefer Maharil (Minhagei Maharil), the customs of R. Jacob Moellin compiled by his pupil Zalman of St. Goar; Zunz cites an edition by folio and names 'ed. Sabionetta' (Sabbioneta 1556)", "probable", r"\bMaha[rn]il\b", ["Mahanil (misprint)"])
add(H, "Isserlein", "Israel Isserlein", "R. Israel Isserlein (c. 1390-1460, Wiener Neustadt), Pesakim u-Ketavim (printed with Terumat ha-Deshen, Venice 1519); cited by number. 'Isserlein bei Sef. Schemot' = cited after Sefer Shemot", "certain", r"Iss[ec]rlein(?= N\.| \d| bei| Terumat| \()")
add(H, "Terumat-ha-deschen", "*Terumat ha-Deshen*", "Israel Isserlein, Terumat ha-Deshen (responsa, Venice 1519); cited by number", "certain", r"Terumat-?\s?ha-?\s?deschen")
add(H, "Juda Minz", "Judah Minz", "R. Judah Minz (c. 1408-1508, Padua), Responsa (Venice 1553), cited by number or folio; with his Seder Gittin va-Halitsah ('Juda Minz in Seder Get')", "certain", r"Juda Minz")
add(H, "Seder Get", "*Seder Get*", "Judah Minz, Seder Gittin va-Halitsah (rules for bills of divorce, with lists of names), printed with his responsa (Venice 1553); cited by §", "probable", r"Seder Get")
add(H, "Meir Padua", "Meir of Padua", "R. Meir Katzenellenbogen of Padua (Maharam Padua, 1482-1565), Responsa (Venice 1553); cited by number", "certain", r"Meir Padua")
add(H, "Meir Rothenburg", "Meir of Rothenburg", "R. Meir b. Baruch of Rothenburg (c. 1215-1293), Responsa; Zunz names ed. Cremona 1557, and the numbers above 900 fit the Prague 1608 edition", "certain", r"Meir Rothenb", ["Meir Rothenb. RgA."])
add(H, "Kolon", "Joseph Colon", "R. Joseph Colon (Maharik, c. 1420-1480, Italy), Responsa (Venice 1519; 'ed. Crem.' = Cremona 1557); cited by number (N.) and folio (f.)", "certain", r"\b(?:Kolon|Colon)\b", ["Jos. Kolon", "Colon"])
add(H, "ben Scheschet", "Isaac ben Sheshet", "R. Isaac b. Sheshet Perfet (Ribash, 1326-1408, Barcelona and Algiers), Responsa (Constantinople 1546/47); cited by number", "certain", r"(?:[Bb]en|b\.) Scheschet", ["b. Scheschet", "Is. b. Scheschet", "Ben Scheschet RGA."])
add(H, "Sim. Duran", "Simeon Duran", "R. Simeon b. Zemah Duran (Rashbaz, 1361-1444, Algiers), Responsa Sefer ha-Tashbets (Amsterdam 1738-41), cited by part (Th. 1-3) and number", "certain", r"(?<!b\. )(?:Sim\.|Simeon) Duran", ["Simeon Duran"])
add(H, "Sal. Duran", "Solomon Duran", "R. Solomon b. Simeon Duran (Rashbash, c. 1400-1467, Algiers), Responsa (Livorno 1742); cited by number", "certain", r"Sal[.,] (?:b\. Sim\. )?Duran", ["Sal. b. Sim. Duran"])
add(H, "Nissim", "Nissim Gerondi", "R. Nissim b. Reuben Gerondi (Ran, d. c. 1376, Barcelona), Responsa (Rome c. 1545); cited by number", "certain", r"Nissim N\.")
add(H, "Ascher", "Asher ben Jehiel", "R. Asher b. Jehiel (Rosh, c. 1250-1327, Germany and Toledo), Responsa, cited by kelal and section (68, 8) or number; Zunz names the editions of 1552 (Venice) and 1587", "certain", r"\bAscher (?:N\.|\d|f\.|Rechtsg|u\. A)|bei Ascher", ["Ascher Rechtsg."])
add(H, "Ascheri", "Asher ben Jehiel, *Piskei ha-Rosh*", "R. Asher b. Jehiel, Piskei ha-Rosh (halakhic digest on the Talmud), cited by tractate, chapter and section", "certain", r"Ascheri (?:Gittin|Kidduschin)")
add(H, "Addereth", "Solomon ibn Adret", "R. Solomon b. Abraham ibn Adret (Rashba, c. 1235-1310, Barcelona), Responsa, cited by part and number", "certain", r"Addereth")
add(H, "Elia Misrachi", "Elijah Mizrahi", "R. Elijah Mizrahi (c. 1450-1526, Constantinople), Responsa (Constantinople 1560); cited by number", "certain", r"Elia Mis-?\s?rachi")
add(H, "Salomo Luria", "Solomon Luria", "R. Solomon Luria (Maharshal, c. 1510-1574, Lublin), Responsa (Lublin 1574); cited by number", "certain", r"Salomo Luria N")
add(H, "Jam schel Schelomo", "*Yam shel Shelomo*", "Solomon Luria, Yam shel Shelomo on tractate Kiddushin, cited by folio", "certain", r"Jam schel Schelomo zu")
add(H, "Tam Jachija", "Tam ibn Yahya", "R. Tam ibn Yahya (c. 1470-1542, Constantinople), Responsa Ohalei Tam (printed in Tummat Yesharim, Venice 1622); cited by number", "certain", r"Tam Jachija N")
add(H, "Elieser b. Nathan", "Eliezer ben Nathan", "R. Eliezer b. Nathan of Mainz (Raavan, c. 1090-1170), Even ha-Ezer (Sefer Raavan, Prague 1610); cited by folio", "certain", r"Elieser (?:ben|b\.) ?Nathan(?! Isserlein)|Elieser b\.Nathan", ["Elieser ben Nathan"])
add(H, "Eben haeser", "*Even ha-Ezer* (Eliezer ben Nathan)", "In 'Eben haeser 118' (with cod. Kennicott 251, for the name Sinai) probably the Even ha-Ezer of Eliezer b. Nathan, § 118; elsewhere 'Eben ha-eser' is the part of the Tur / Shulhan Arukh on marriage law, to which Lebusch and Samuel de Medina are cited", "probable", r"Eben haeser 118")
add(H, "Sefer hajaschar", "*Sefer ha-Yashar*", "Rabbenu Tam (R. Jacob b. Meir, c. 1100-1171), Sefer ha-Yashar (responsa and novellae; Vienna 1811), cited by § or folio", "certain", r"Sefer ha-?\s?jaschar")
add(H, "Semag", "*Semag*", "R. Moses of Coucy (13th century), Sefer Mitsvot Gadol, cited by folio ('ed. 1547' = Venice 1547)", "certain", r"\bS[ae]mag\b")
add(H, "Isaac Stein zu Semag", "Isaac Stein on *Semag*", "R. Isaac Stein (15th century, Regensburg), commentary on the Sefer Mitsvot Gadol (Constantinople 1520), cited by folio", "probable", r"Isaac Stein")
add(H, "Tosafot", "Tosafot", "Tosafot (12th-13th-century glosses on the Babylonian Talmud), cited by tractate and folio", "certain", r"Tosafot")
add(H, "Daat Sekenim", "*Da'at Zekenim*", "Da'at Zekenim mi-Ba'alei ha-Tosafot (Tosafist commentary on the Torah), Livorno 1783; cited by folio", "certain", r"Daat[- ]Sekenim")
add(H, "Raschi", "Rashi", "Rashi (R. Solomon b. Isaac, 1040-1105), commentary on the Babylonian Talmud ('Raschi zu Gittin f. 34 b')", "certain", r"Raschi zu")
add(H, "Aruch", "*Arukh*", "R. Nathan b. Jehiel of Rome (1035-1106), Arukh (Talmudic lexicon), cited s. v.", "certain", r"\bAruch\b")
add(H, "Schibole haleket", "*Shibbolei ha-Leket*", "R. Zedekiah b. Abraham Anav (13th century, Rome), Shibbolei ha-Leket (Venice 1546), cited by §", "certain", r"Schibole")
add(H, "Mordechai", "*Mordekhai*", "R. Mordecai b. Hillel (d. 1298), Sefer ha-Mordekhai (halakhic compendium on the Talmud), cited by tractate and chapter", "certain", r"(?<!Dod )Mordechai (?:Jeba|Gittin)|bei Mordechai")
add(H, "Hagahot Maimoniot", "*Hagahot Maimuniyyot*", "Hagahot Maimuniyyot (glosses to Maimonides' Mishneh Torah by R. Meir ha-Kohen, late 13th century), with the responsa appended to its books (Ishut, Kinyan, Mishpatim, Tefillah, Sefer Torah)", "certain", r"Hagah(?:ot|\.) Maimoniot", ["Hagah. Maimoniot"])
add(H, "Recanate", "Recanati", "R. Menahem Recanati (c. 1250-1310, Italy), Piskei Halakhot (Bologna 1538), cited by number", "certain", r"Recanate")
add(H, "Immanuel", "Immanuel of Rome", "Immanuel b. Solomon of Rome (c. 1261-after 1328), Mahbarot Immanuel (Brescia 1491), cited by Mahberet (c.)", "certain", r"Immanuel c\.")
add(H, "Jerucham", "Jeroham", "R. Jeroham b. Meshullam (14th century, Provence and Toledo), Toledot Adam ve-Havah (Constantinople 1516), cited by folio", "probable", r"Jerucham f\.")
add(H, "Mate-Mosche", "*Matteh Moshe*", "R. Moses Mat of Przemyśl (c. 1551-1606), Matteh Moshe (Cracow 1591), cited by § and folio", "certain", r"Mate-Mosche")
add(H, "Maasebuch", "*Mayse-bukh*", "Mayse-bukh (Yiddish collection of tales, Basel 1602), cited by chapter (tale)", "certain", r"Maasebuch")
add(H, "Nizzachon", "*Sefer ha-Nitsaḥon*", "R. Yom Tov Lipmann Mühlhausen (c. 1360-after 1420), Sefer ha-Nitsaḥon (ed. Altdorf 1644); 'Anf.' = the beginning, where the author's name Lipman stands", "certain", r"Nizzachon")
add(H, "R. Jechiel disputat.", "Disputation of Jehiel of Paris", "Vikkuaḥ Rabbenu Yeḥiel mi-Paris (Hebrew account of the Paris disputation of 1240), printed in Wagenseil, Tela ignea Satanae (Altdorf 1681)", "certain", r"Jechiel disputat")
add(H, "Moses Alschech", "Moses Alshekh", "R. Moses Alshekh (c. 1508-after 1593, Safed), Responsa (Venice 1605), cited by number", "certain", r"(?:Moses|Mos\.) Al-?\s?schech", ["Mos. Alschech"])
add(H, "Moses Alaschkar", "Moses Alashkar", "R. Moses Alashkar (1466-1542, Egypt), Responsa (Sabbioneta 1554), cited by folio", "certain", r"Moses Alaschkar")
add(H, "Mos. de Trani", "Moses di Trani", "R. Moses b. Joseph di Trani (Mabit, 1500-1580, Safed), Responsa (Venice 1629-30), cited by volume and number", "certain", r"de Trani")
add(H, "Sam. de Medina", "Samuel de Medina", "R. Samuel de Medina (Maharashdam, 1506-1589, Salonika), Responsa (Salonika 1594-98), cited on the part Even ha-Ezer by number and folio", "certain", r"(?:Samuel|Sam\.) de Medina", ["Samuel de Medina"])
add(H, "Moses Israels", "Moses Isserles", "R. Moses Isserles (Rema, c. 1530-1572, Cracow), Responsa (Cracow 1640); Zunz writes the name in its German form 'Israels'", "certain", r"Moses Israels")
add(H, "Chajim Schabthai", "Ḥayyim Shabbetai", "R. Hayyim Shabbetai (d. 1647, Salonika), Responsa Torat Ḥayyim (Salonika 1713-22), cited by number", "certain", r"Chajim Schab")
add(H, "Samuel Aboab", "Samuel Aboab", "R. Samuel Aboab (1610-1694, Venice), Responsa Devar Shemuel (Venice 1702), cited by number", "certain", r"(?:Samuel|Sam\.) Aboab", ["Sam. Aboab"])
add(H, "David Cohen", "David ha-Kohen of Corfu", "R. David b. Ḥayyim ha-Kohen of Corfu (d. c. 1530), Responsa (Constantinople 1537), cited by number", "certain", r"David Cohen")
add(H, "David b. Simra", "David ibn Zimra", "R. David b. Solomon ibn Zimra (Radbaz, 1479-1573, Egypt and Safed), Responsa; cited by volume and number, and 'ed. Livorno' (Livorno 1652)", "certain", r"David (?:b\.|ben) Simra")
add(H, "Jos. Karo", "Joseph Karo", "R. Joseph Karo (1488-1575, Safed), Responsa; cited by folio: probably Teshuvot Beit Yosef (Salonika 1598) rather than Avkat Rokhel. Which collection is meant is uncertain", "probable", r"Jos(?:\.|ef) Karo")
add(H, "Jomtob Zahalon", "Yom Tov Tsahalon", "R. Yom Tov Tsahalon (c. 1559-1638, Safed), Responsa (Venice 1694), cited by number", "certain", r"Jomtob Zahalon")
add(H, "Simson Marpurgo", "Samson Morpurgo", "R. Samson Morpurgo (1681-1740, Ancona), Responsa Shemesh Tsedakah (Venice 1743), cited by part and folio", "certain", r"Simson Marpurgo")
add(H, "Lebusch zu Eben ha-eser", "*Levush*", "R. Mordecai Jaffe (c. 1530-1612), Levush, the part on Even ha-Ezer (Levush ha-Butz ve-Argaman), § 129 with its list of names for bills of divorce", "certain", r"Lebusch")
add(H, "Chawot Jair", "*Ḥavvot Ya'ir*", "R. Jair Hayyim Bacharach (1638-1702), Responsa Havvot Ya'ir (Frankfurt 1699), its preface", "certain", r"Chawot Jair")
add(H, "Chut haschani", "*Ḥut ha-Shani*", "Ḥut ha-Shani, responsa of R. Samuel Bacharach and others, ed. Jair Hayyim Bacharach (Frankfurt 1679)", "certain", r"Chut haschani")
add(H, "Darke-Noam", "*Darkhei No'am*", "R. Mordecai ha-Levi (d. 1684, Cairo), Responsa Darkhei No'am (Venice 1697), cited by folio", "certain", r"Darke-Noam")
add(H, "Semirot-Israel", "*Zemirot Yisrael*", "Israel Najara (c. 1555-c. 1625), Zemirot Yisrael (hymns; Safed 1587, Venice 1599-1600), cited by folio", "certain", r"Semirot-Israel")
add(H, "Menachem Merseburg nimukim", "Menahem of Merseburg, *Nimmukim*", "R. Menahem of Merseburg (14th century), Nimmukim (legal decisions), printed with the responsa of Jacob Weil (Venice 1523), cited by folio", "probable", r"Menachem Merseburg")
add(H, "Israel Bruna", "Israel Bruna", "R. Israel Bruna (c. 1400-1480, Regensburg), Responsa; cited by Zunz after Sefer Shemot ('Israel Bruna bei Sef. Schemot')", "certain", r"Israel Bruna")
add(H, "Chobat halebabot", "*Ḥovot ha-Levavot*", "Bahya ibn Paquda (11th century), Hovot ha-Levavot in Judah ibn Tibbon's Hebrew translation, its preface", "certain", r"Chobat halebabot")
add(H, "More-Nebochim ed. Sabionetta", "*Guide of the Perplexed*", "Maimonides, Moreh Nevukhim (Guide of the Perplexed), Hebrew, Sabbioneta 1553: its title page", "certain", r"More-Nebochim")
add(H, "שאלות שאול הכהן", "*She'elot Sha'ul ha-Kohen*", "Questions of R. Saul ha-Kohen Ashkenazi of Candia to Isaac Abravanel, with Abravanel's answers (Venice 1574), cited by folio", "certain", r"שאלות שאול")
add(H, "מלות הגיון ed. Seb. Münster", "*Millot ha-Higgayon*", "Maimonides, Millot ha-Higgayon (treatise on logic), ed. Sebastian Münster (Basel 1527): its end (colophon)", "certain", r"מלות הגיון")
add(H, "גנת ורדים", "*Ginnat Veradim*", "Ginnat Veradim, responsa of R. Abraham b. Mordecai ha-Levi (Cairo, d. 1712), Constantinople 1716-17; cited by part and folio", "probable", r"גנת ורדים")
add(H, "Aben Esra", "Abraham ibn Ezra", "Abraham ibn Ezra (1089-1164), named as using the name Themim; no work stated", "certain", r"Aben Esra")
add(H, "Abu harun", "Moses ibn Ezra", "Abu Harun = Moses ibn Ezra (c. 1055-after 1138), named as using the name Themim (in his Arabic poetics); no work stated", "probable", r"Abu harun")
add(H, "Sef. Schemot", "*Sefer Shemot*", "A Hebrew handbook of men's and women's names and their spellings for bills of divorce (gittin), cited by folio and s. v.; Zunz cites Isserlein and Israel Bruna through it. Author and edition not identified with certainty", "probable", r"Sef(?:er|\.),? ?Schemot", ["Sefer Schemot"])
add(H, "Nachlat-Schiba", "*Naḥalat Shivah*", "R. Samuel b. David Moses ha-Levi (1625-1681), Naḥalat Shivah (formularies for legal documents, with a list of names for bills of divorce; Amsterdam 1667), cited by folio", "certain", r"Nachlat[- ]?\s?Schiba")
add(H, "Bet-Samuel", "*Beit Shmuel*", "R. Samuel b. Uri Shraga Phoebus (17th century), Beit Shmuel, commentary on Shulhan Arukh Even ha-Ezer (Dyhernfurth 1689), with its list of names for bills of divorce", "certain", r"Bet[- ]Samuel")
add(H, "Pachad-Jizchak", "*Paḥad Yitsḥak*", "R. Isaac Lampronti (1679-1756, Ferrara), Paḥad Yitsḥak (talmudic encyclopedia, Venice 1750 ff.), cited s. v., by letter and folio", "certain", r"Pachad[- ]Jizchak")

# ---------- CHRONICLES ----------
C = "chronicles"
add(C, "Juchasin", "*Yuḥasin*", "Abraham Zacuto (c. 1452-c. 1515), Sefer Yuḥasin (chronicle of rabbinic scholars and world history), cited by folio; the edition is not stated (probably Cracow 1580-81 or Amsterdam 1717)", "certain", r"Ju-?\s?chasin")
add(C, "Seder hadorot", "*Seder ha-Dorot*", "R. Jehiel Heilprin (1660-1746), Seder ha-Dorot (Karlsruhe 1769), cited by folio and column", "certain", r"Seder [Hh]a-?\s?dorot")
add(C, "Kore ha-Dorot", "*Kore ha-Dorot*", "David Conforte (1618-c. 1690), Kore ha-Dorot (Venice 1746), cited by folio", "certain", r"Kore ha-[Dd]orot")
add(C, "Schalschelet", "*Shalshelet ha-Kabbalah*", "Gedaliah ibn Yahya (1515-1587), Shalshelet ha-Kabbalah (Venice 1587), cited by folio", "certain", r"Schalschelet")
add(C, "Zemach David", "*Tsemaḥ David*", "David Gans (1541-1613), Tsemaḥ David (Prague 1592; later editions with a continuation), cited by year of the world (ad A. 5451)", "certain", r"Zemach David")
add(C, "Binjamin", "Benjamin of Tudela", "Benjamin of Tudela (12th century), Sefer Massa'ot (Travels), cited by page of an edition Zunz does not name (perhaps C. L'Empereur, Leiden 1633)", "certain", r"Binjamin(?:s Reisen| p\.)", ["Binjamins Reisen"])
add(C, "Tachkemoni", "*Taḥkemoni*", "Judah al-Harizi (c. 1165-1225), Taḥkemoni (maqamat; Constantinople 1578, Amsterdam 1729), cited by gate (c.) and folio", "certain", r"Tachk(?:emoni|em\.|em\b)", ["Tachkem."])
add(C, "Dod Mordechai", "*Dod Mordekhai*", "Mordecai b. Nisan (Karaite, Kukizów, c. 1700), Dod Mordekhai (on the Karaites and their writers), ed. J. C. Wolf, Hamburg 1714; cited by page", "certain", r"Dod\.? Mord", ["Dod Mord."])
add(C, "Seder olam sutta", "*Seder Olam Zuta*", "Seder Olam Zuta (chronicle of the generations and the exilarchs, c. 8th century)", "certain", r"Seder olam sutta")
add(C, "Scherira Gaon", "Sherira Gaon", "Sherira Gaon (c. 906-1006), Epistle (Iggeret Rav Sherira Gaon, 987) on the history of the tradition", "certain", r"Scherira Gaon")
add(C, "Nathan Cohen", "Nathan ha-Bavli", "Nathan ha-Kohen ha-Bavli (10th century), account of the Babylonian exilarchate and academies (printed with Yuḥasin)", "probable", r"Nathan Cohen")
add(C, "Schebet Jehuda", "*Shevet Yehudah*", "Solomon ibn Verga (15th-16th century), Shevet Yehudah (chronicle of persecutions; Adrianople c. 1550), cited by section and folio", "certain", r"Schebet Jehuda")
add(C, "Josef hakohen", "Joseph ha-Kohen", "Joseph ha-Kohen (1496-1578), Divrei ha-Yamim le-Malkhei Tsarfat u-Malkhei Beit Ottoman (Sabbioneta 1554), cited by folio", "certain", r"Josef h[ao]kohen", ["Josef hakohen Dibre hajamim"])
add(C, "Jesod olam", "*Yesod Olam*", "Isaac Israeli b. Joseph (Toledo, 14th century), Yesod Olam (astronomy, with a chronicle in part 4; Berlin 1777)", "certain", r"Jesod olam")

# ---------- SCHOLARS ----------
S_ = "scholars"
add(S_, "Würfel", "Würfel", "Andreas Würfel (1718-1769), Historische Nachrichten von der Juden-Gemeinde, welche ehehin in der Reichsstadt Nürnberg angericht gewesen, Nuremberg 1755; cited by page (S.)", "certain", r"Würfel(?! die Juden)")
add(S_, "Würfel die Judengemeinde zu Fürth", "Würfel, *Fürth*", "Andreas Würfel, Historische Nachricht von der Judengemeinde in dem Hofmarkt Fürth, Frankfurt 1754", "certain", r"Würfel die Juden")
add(S_, "Ulrich", "Ulrich", "Johann Caspar Ulrich (1705-1768), Sammlung jüdischer Geschichten, welche sich mit diesem Volk in dem XIII. und folgenden Jahrhunderten bis auf MDCCLX in der Schweitz von Zeit zu Zeit zugetragen, Basel 1768; cited by page", "certain", r"Ul-?\s?rich S\.")
add(S_, "Schudt", "Schudt", "Johann Jacob Schudt (1664-1722), Jüdische Merckwürdigkeiten, Frankfurt and Leipzig 1714-1718, 4 parts (Th.); part 4 consists of continuations (Forts.) and an appendix (Anhang)", "certain", r"Schudt")
add(S_, "Senkenberg", "Senckenberg", "Heinrich Christian von Senckenberg (1704-1768), Selecta juris et historiarum tum anecdota tum iam edita, sed rariora, Frankfurt 1734-1742, 6 vols; cited by volume (t.) and page", "certain", r"Senken-?\s?berg")
add(S_, "Tovey", "Tovey", "D'Blossiers Tovey (1692-1745), Anglia Judaica, or the History and Antiquities of the Jews in England, Oxford 1738; cited by page", "certain", r"Tovey")
add(S_, "Königshoven", "Königshofen", "Jacob Twinger von Königshofen (1346-1420), Die älteste teutsche so wol allgemeine als insonderheit elsassische und straßburgische Chronicke, ed. Johann Schilter, Strasbourg 1698; cited by page", "certain", r"Königs-?\s?hoven")
add(S_, "Wolf", "Wolf", "Johann Christoph Wolf (1683-1739), Bibliotheca Hebraea, Hamburg and Leipzig 1715-1733, 4 vols; cited by volume (t.) and page", "certain", r"\bW(?:olf)?\.? (?:biblioth\. )?t\. ?\d", ["Wolf biblioth.", "W. t."])
add(S_, "Wesseling", "Wesseling", "Peter Wesseling (1692-1764), Diatribe de Judaeorum archontibus ad inscriptionem Berenicensem, Utrecht 1738; cited by page", "certain", r"Wes-?\s?seling")
add(S_, "Fabretti", "Fabretti", "Raffaele Fabretti (1618-1700), Inscriptionum antiquarum quae in aedibus paternis asservantur explicatio, Rome 1699; cited by page", "certain", r"Fabretti")
add(S_, "Simonis onomastic.", "Simonis", "Johann Simonis (1698-1768), Onomasticum Veteris Testamenti, Halle 1741; cited by page", "certain", r"Simonis")
add(S_, "Schleussner lexic.", "Schleusner", "Johann Friedrich Schleusner (1759-1831), Novum lexicon graeco-latinum in Novum Testamentum, Leipzig 1792 (and later editions); cited s. v.", "certain", r"Schleussner")
add(S_, "Basnage hist. des Juifs", "Basnage", "Jacques Basnage (1653-1723), Histoire des Juifs depuis Jésus-Christ jusqu'à présent, new ed. The Hague 1716, 15 vols; cited by volume and page", "certain", r"Basnage")
add(S_, "Hody", "Hody", "Humphrey Hody (1659-1707), De Bibliorum textibus originalibus, versionibus Graecis et Latina Vulgata, Oxford 1705 (book 1 against Aristeas); cited by chapter and §", "certain", r"\bHody")
add(S_, "Wagenseil", "Wagenseil", "Johann Christoph Wagenseil (1633-1705): Tela ignea Satanae (Altdorf 1681) with the 'Confutatio libri Toldos Jeschu' ('confut. Toldos'); De sacri Rom. imperii libera civitate Noribergensi commentatio (Altdorf 1697, 'de civitate Norimb.') with the appended Buch von der Meister-Singer holdseligen Kunst ('Meister-Singer')", "certain", r"Wagen-?\s?seil|Meister-Singer")
add(S_, "Thomas de Pinedo", "Pinedo", "Thomas de Pinedo (1614-1679), edition of Stephanus of Byzantium, De urbibus, with commentary (Amsterdam 1678)", "certain", r"Pinedo")
add(S_, "Gesenius über Punische Schrift", "Gesenius", "Wilhelm Gesenius (1786-1842), Paläographische Studien über phönizische und punische Schrift, Leipzig 1835", "probable", r"Gesenius")
add(S_, "Nolde hist. Idumaea", "Nolde", "Christian Nolde (Noldius, 1626-1683), Historia Idumaea, seu de vita et gestis Herodum diatribe (Franeker 1660; reprinted in Havercamp's Josephus)", "probable", r"Nolde")
add(S_, "Niebuhr Römische Geschichte", "Niebuhr", "Barthold Georg Niebuhr (1776-1831), Römische Geschichte, Berlin 1811-1832 (Th. 1, 3rd ed. 1828)", "certain", r"Niebuhr")
add(S_, "Zunz a. a. O.", "Zunz, *Gottesdienstliche Vorträge*", "Leopold Zunz, Die gottesdienstlichen Vorträge der Juden, historisch entwickelt, Berlin 1832; cited after the first mention as 'Zunz a. a. O.' or 'Zunz S.'", "certain", r"Zunz(?:: Die gottes| a\. a\. O\.| S\.| ib\.)", ["Zunz: Die gottesdienstlichen Vorträge", "Zunz S."])
add(S_, "Zunz Analekten", "Zunz, \"Analekten\"", "Leopold Zunz, 'Analekten', in Abraham Geiger's Wissenschaftliche Zeitschrift für jüdische Theologie, vols. 2-3 (1836-1837); cited by volume (B.) and page", "certain", r"Zunz Ana-?\s?lekten")
add(S_, "Zunz in Raschi", "Zunz, \"Raschi\"", "Leopold Zunz, 'Salomon ben Isaac, genannt Raschi', Zeitschrift für die Wissenschaft des Judenthums 1 (1823), pp. 277-384", "certain", r"in Raschi S\.")
add(S_, "Fürst Lehrgebäude", "Fürst", "Julius Fürst (1805-1873), Lehrgebäude der aramäischen Idiome mit Bezug auf die indo-germanischen Sprachen, Leipzig 1835", "certain", r"Fürst Lehrgeb")
add(S_, "Delitzsch jüdische Poesie", "Delitzsch", "Franz Delitzsch (1813-1890), Zur Geschichte der jüdischen Poësie vom Abschluss der heiligen Schriften Alten Bundes bis auf die neueste Zeit, Leipzig 1836", "certain", r"Delitzsch")
add(S_, "Rapoport", "Rapoport", "Solomon Judah Rapoport (1790-1867), biographies in Bikkurei ha-Ittim: R. Nathan (author of the Arukh; 1829), Kalir (1829), R. Hai Gaon (1828); cited by page (S.) or note (Anm.)", "certain", r"Rapoport")
add(S_, "Geiger: Was hat Mohammed", "Geiger", "Abraham Geiger (1810-1874), Was hat Mohammed aus dem Judenthume aufgenommen?, Bonn 1833", "certain", r"Geiger: Was")
add(S_, "Casiri", "Casiri", "Miguel Casiri (1710-1791), Bibliotheca Arabico-Hispana Escurialensis, Madrid 1760-1770, 2 vols; cited by volume and page", "certain", r"Casiri")
add(S_, "de Boissi dissertations", "de Boissy", "Louis-Michel de Boissy (1725-1788), Dissertations critiques pour servir d'éclaircissemens à l'histoire des Juifs, avant et depuis Jésus-Christ, Paris 1785, 2 vols", "certain", r"de Boissi")
add(S_, "Preuves ... hist. géner. de Languedoc", "*Histoire générale de Languedoc*", "Claude de Vic and Joseph Vaissète, Histoire générale de Languedoc, Paris 1730-1745; the documents (Preuves) of vol. 1 (1730), cited by number and column/page", "certain", r"Preuves")
add(S_, "Fabricius delectus argumentorum", "Fabricius", "Johann Albert Fabricius (1668-1736), Delectus argumentorum et syllabus scriptorum qui veritatem religionis christianae ... asseruerunt, Hamburg 1725", "certain", r"Fabricius")
add(S_, "Herbelot", "d'Herbelot", "Barthélemy d'Herbelot (1625-1695), Bibliothèque orientale, Paris 1697; cited by page", "certain", r"Herbelot")
add(S_, "Uri catal. codd. hebr.", "Uri", "Johannes Uri (1724-1796), Bibliothecae Bodleianae codicum manuscriptorum orientalium ... catalogus, Oxford 1787; cited by codex number or page", "certain", r"\bUri (?:catal|p\.)")
add(S_, "Assemani", "Assemani", "Stefano Evodio and Giuseppe Simone Assemani, Bibliothecae Apostolicae Vaticanae codicum manuscriptorum catalogus, part 1 vol. 1 (Hebrew manuscripts), Rome 1756", "certain", r"Assemani")
add(S_, "Bartolocci biblioth.", "Bartolocci", "Giulio Bartolocci (1613-1687), Bibliotheca magna rabbinica, Rome 1675-1693, 4 vols; cited by volume and page", "certain", r"Barto-?\s?locci")
add(S_, "de Rossi Annal.", "de Rossi, *Annales*", "Giovanni Bernardo de Rossi (1742-1831), Annales hebraeo-typographici (sec. XV, Parma 1795; ab anno 1501 ad 1540, Parma 1799); which volume is meant is not marked", "probable", r"de Rossi Annal")
add(S_, "de Rossi catal. codd.", "de Rossi, *Catalogue*", "G. B. de Rossi, Mss. codices hebraici bibliothecae I. B. De-Rossi, Parma 1803, 3 vols; cited by volume and page", "certain", r"de Rossi catal")
add(S_, "de Rossi de ignotis editionib.", "de Rossi, *De ignotis editionibus*", "G. B. de Rossi, De ignotis nonnullis antiquissimis hebr. textus editionibus, Erlangen 1782", "probable", r"de ignotis")
add(S_, "Oppenheim. Katalog", "Oppenheim catalogue", "Kohelet David, catalogue of the library of R. David Oppenheim (Hamburg 1826); cited by page and number", "certain", r"Oppenheim\. Katalog")
add(S_, "catalog. codd. Uffenbach.", "Uffenbach catalogue", "Bibliotheca Uffenbachiana mstorum (catalogue of the manuscripts of Zacharias Conrad von Uffenbach), Halle 1720", "probable", r"catalog\. codd\. Uffen")
add(S_, "de Castro biblioteca", "de Castro", "José Rodríguez de Castro (1739-1789), Biblioteca española, vol. 1 (Rabbinic writers), Madrid 1781", "certain", r"de Castro")
add(S_, "Rivantella catal. codd.", "Rivautella", "Antonio Rivautella, Francesco Berta and Giuseppe Pasini, Codices manuscripti Bibliothecae Regii Taurinensis Athenaei, Turin 1749 (vol. 1: Hebrew manuscripts). Zunz's 'Rivantella' is a misprint or misreading of Rivautella", "probable", r"Rivantella")
add(S_, "Biscioni catal. Bibl. Laurent.", "Biscioni", "Anton Maria Biscioni (1674-1756), Bibliothecae Mediceo-Laurentianae catalogus (Hebrew and Greek manuscripts), Florence 1752 (8° ed. 1757); its preface", "certain", r"Biscioni")
add(S_, "Schem hagedolim", "*Shem ha-Gedolim*", "Ḥayyim Joseph David Azulai (1724-1806), Shem ha-Gedolim (bio-bibliographical lexicon; Livorno 1774-1786), part 2, cited by folio", "certain", r"Schem hagedolim")
add(S_, "Matt. Paris", "Matthew Paris", "Matthew Paris (c. 1200-1259), Historia major, ed. William Wats (London 1640, reissued 1644); cited by page", "certain", r"Matt(?:haeus|\.) Paris")
add(S_, "Dufresne gloss.", "Du Cange", "Charles du Fresne, sieur du Cange, Glossarium ad scriptores mediae et infimae latinitatis, with the supplement ('suppl.') of P. Carpentier (Paris 1766); cited s. v.", "certain", r"Dufresne")
add(S_, "Schunck cod. dipl.", "Schunck", "Friedrich Christian Johann Schunck, Codex diplomaticus (Beyträge zur Mainzer Geschichte mit Urkunden), Mainz and Frankfurt 1797; cited by page", "probable", r"Schunc?k")
add(S_, "Giovanni l'Ebraismo", "Di Giovanni", "Giovanni Di Giovanni (1699-1753), L'Ebraismo della Sicilia, Palermo 1748; cited by page", "certain", r"Giovanni")
add(S_, "König Annalen", "König", "Anton Balthasar König, Annalen der Juden in den preussischen Staaten, besonders in der Mark Brandenburg, Berlin 1790; cited by page", "certain", r"König (?:Annalen|S\.)")
add(S_, "Zimmermann", "Zimmermann", "Uncertain: Zunz gives 'Zimmermann die Juden in Schlesien'; perhaps the section on the Jews in Friedrich Albert Zimmermann, Beyträge zur Beschreibung von Schlesien (Brieg 1783-1796)", "guess", r"Zimmermann")
add(S_, "Depping", "Depping", "Georges-Bernard Depping (1784-1853), Les Juifs dans le moyen âge, Paris 1834; cited by page or year", "certain", r"Depping")
add(S_, "Beugnot Les Juifs", "Beugnot", "Arthur Beugnot (1797-1865), Les Juifs d'Occident, Paris 1824", "certain", r"Beugnot")
add(S_, "Spieker die Juden in Deutschland", "Spieker", "Uncertain: a work 'Die Juden in Deutschland' by an author Spieker (perhaps Christian Wilhelm Spieker, 1780-1858); not identified", "guess", r"Spieker")
add(S_, "Schmid das Bürgerrecht der Juden", "Schmid", "Uncertain: a work 'Das Bürgerrecht der Juden in Deutschland' by an author Schmid (also spelled 'Schmidt a. a. O.'); not identified", "guess", r"Schmidt? (?:das Bürgerrecht|a\. a\. O\.)", ["Schmidt a. a. O."])
add(S_, "Canzler", "Canzler", "Uncertain: a German work on German personal names by an author Canzler, cited by page for Old High German name forms and for a polemic against Jewish names (S. 164, 167); not identified", "guess", r"Canz-?\s?ler")
add(S_, "Wiarda", "Wiarda", "Tileman Dothias Wiarda (1746-1826), Ueber deutsche Vornamen und Geschlechtsnamen, Berlin 1800; cited by page", "certain", r"Wiarda")
add(S_, "Wachter specim. glossar.", "Wachter", "Johann Georg Wachter (1673-1757), Specimen glossarii germanici, Leipzig 1727", "probable", r"Wachter")
add(S_, "Grimms Grammatik", "Grimm", "Jacob Grimm, Deutsche Grammatik, part 2, Göttingen 1826", "certain", r"Grimms Grammatik")
add(S_, "Schottel", "Schottelius", "Justus Georg Schottelius (1612-1676), Ausführliche Arbeit von der Teutschen HaubtSprache, Braunschweig 1663 (its list of German names); cited by page", "probable", r"Schottel")
add(S_, "v. Hagen Jahrbuch", "von der Hagen", "Friedrich Heinrich von der Hagen (ed.), Germania: Neues Jahrbuch der Berlinischen Gesellschaft für deutsche Sprache und Alterthumskunde, vol. 1, Berlin 1836", "probable", r"v\. Hagen")
add(S_, "Würdtwein nova subsidia", "Würdtwein", "Stephan Alexander Würdtwein (1722-1796), Nova subsidia diplomatica, Heidelberg 1781-1792, 14 vols; cited by volume and page", "certain", r"Würdtwein")
add(S_, "Meibom scriptor. rer. germanic.", "Meibom", "Heinrich Meibom the Younger (1638-1700), Rerum Germanicarum tomi III (Scriptores rerum Germanicarum), Helmstedt 1688", "certain", r"Meibom")
add(S_, "Lehmann Speiersche Chronik", "Lehmann", "Christoph Lehmann (1568-1638), Chronica der Freyen Reichs Statt Speyr, ed. Frankfurt 1698; cited by page", "certain", r"Lehmann")
add(S_, "Herzog Elsassische Chronik", "Hertzog", "Bernhard Hertzog (1537-1596), Chronicon Alsatiae: Edelsasser Chronik, Strasbourg 1592; cited by book (B.) and page", "certain", r"Herzog")
add(S_, "Alsatia diplom.", "*Alsatia diplomatica*", "Johann Daniel Schöpflin (1694-1771), Alsatia aevi Merovingici, Carolingici, Saxonici, Salici, Suevici diplomatica, Mannheim 1772-1775; its index", "certain", r"Alsatia dipl")
add(S_, "Crusius Schwäbische Chronik", "Crusius", "Martin Crusius (1526-1607), Schwäbische Chronick, German trans. by J. J. Moser, Frankfurt 1733; cited by part and page", "certain", r"Crusius")
add(S_, "Scheppler Aufhebung des Leibzolls", "Scheppler", "Franz Joseph Scheppler, Ueber die Aufhebung des Leibzolls der Juden (Aschaffenburg 1805)", "probable", r"Scheppler")
add(S_, "Schickard ius regium", "Schickard", "Wilhelm Schickard (1592-1635), Mishpat ha-Melekh, Jus regium Hebraeorum, Strasbourg 1625", "certain", r"Schickard")
add(S_, "Baron. Annal.", "Baronius", "Caesar Baronius (1538-1607), Annales ecclesiastici, cited by year", "certain", r"Baron\. Annal")
add(S_, "Bellermann zur Erklärung des Poenulus", "Bellermann", "Johann Joachim Bellermann (1754-1842), Versuch einer Erklärung der punischen Stellen im Pönulus des Plautus, Berlin 1806-1808 (school programmes in 'Stücke')", "certain", r"Beller-?\s?mann")
add(S_, "Selig Geschichte", "Selig", "Uncertain: probably Gottfried Selig (1722-1795, a convert who wrote on Jewish life), a work with 'Geschichte' in its title, part 1; not identified", "guess", r"Selig Geschichte")
add(S_, "Ulysses Leben 1681", "*Ulysses Leben*", "Not identified (a book 'Ulysses Leben', 1681, in quarto)", "guess", r"Ulysses Leben")
add(S_, "Hamasef", "*Ha-Me'assef*", "Ha-Me'assef (Hebrew periodical of the Haskalah, Königsberg/Berlin 1784-1811), volume (Jahrg.) 1790; articles by D. Theodor and Aaron Wolfsohn", "certain", r"Hamasef")
add(S_, "Sulamith", "*Sulamith*", "Sulamith (German-Jewish periodical, Dessau 1806-1848), cited by volume (Jahrg.), issue (Heft) and page", "certain", r"Sulamith")
add(S_, "neue Berl. Monatsschrift", "*Neue Berlinische Monatsschrift*", "Friedrich Nicolai, article in the Neue Berlinische Monatsschrift, July 1809", "certain", r"Monatsschrift")
add(S_, "Hamzaref", "*Ha-Metsaref*", "Uncertain: a Hebrew publication 'Ha-Metsaref' (Vienna 1820), cited by number and page; not identified", "guess", r"Hamzaref")
add(S_, "constit. Marchicar.", "*Corpus constitutionum Marchicarum*", "Christian Otto Mylius, Corpus constitutionum Marchicarum, Berlin 1737-1755, cited by volume (t.), section (Abth.), chapter and page", "certain", r"constit\. Mar")
add(S_, "Barrios", "Barrios", "Daniel Levi (Miguel) de Barrios (1635-1701), Sephardi poet in Amsterdam, cited after Wolf, Bibliotheca Hebraea", "certain", r"Barrios")
add(S_, "jüdische Bibel (ed. Blitz)", "Blitz Bible", "Yiddish Bible translation by Jekuthiel Blitz, Amsterdam 1679: its front matter", "certain", r"ed\. Blitz")
add(S_, "Hottinger specim. Tigur.", "Hottinger", "Johann Heinrich Hottinger (1620-1667), probably his Speculum Helvetico-Tigurinum (Zurich 1665) or a related specimen of Zurich history; exact title uncertain", "probable", r"Hottinger")
add(S_, "Léon de Modene Cérémonies", "Leone Modena", "Leone Modena (1571-1648), Historia de' riti hebraici, in the French translation by Richard Simon: Cérémonies et coustumes qui s'observent aujourd'huy parmi les Juifs (Paris 1674, 1681)", "certain", r"Léon de Modene")
add(S_, "Menasse ben Israel de termino vitae", "Menasseh ben Israel", "Menasseh ben Israel (1604-1657), De termino vitae, Amsterdam 1639", "certain", r"Menasse ben Israel")
add(S_, "Blogg Binjan Schelomo", "Blogg", "Salomon Ephraim Blogg (1780-1858), Binjan Schelomo (on the Jewish community of Hanover), Hanover 1832", "probable", r"Blogg")
add(S_, "Amatus Centuria", "Amatus Lusitanus", "Amatus Lusitanus (1511-1568), Curationum medicinalium centuriae; Centuria quinta (first ed. Venice 1557), cited by case number", "certain", r"Amatus Centu")
add(S_, "Selig", "", "", "guess", r"(?!x)x")  # placeholder removed below

E = [e for e in E if e["en"]]

# ---------- MANUSCRIPTS ----------
M = "manuscripts"
add(M, "cod. Rossi", "MS Rossi", "Hebrew manuscripts of the collection of G. B. de Rossi (Parma, now Biblioteca Palatina), cited by the numbers of de Rossi's catalogue (Parma 1803); also 'de Rossi cod.'", "certain", r"cod\. Rossi|de Rossi cod\.", ["de Rossi cod."])
add(M, "cod. Vatican.", "MS Vatican", "Hebrew manuscripts of the Vatican Library, cited by the numbers of Assemani's catalogue (Rome 1756); also 'catal. Vatic. cod.'", "certain", r"cod\. Vatic|Vatic\. cod", ["catal. Vatic. cod."])
add(M, "cod. Kennicott.", "MS Kennicott", "Hebrew Bible manuscripts collated by Benjamin Kennicott, cited by the numbers of his Vetus Testamentum Hebraicum cum variis lectionibus (Oxford 1776-1780)", "certain", r"cod\. Kennicott")
add(M, "cod. Hamb. hebr.", "MS Hamburg", "Hebrew manuscripts of the Hamburg city library (Wolf's and Uffenbach's collections), cited by number and folio", "certain", r"cod\. Hamb")
add(M, "cod. Uffenb.", "MS Uffenbach", "Manuscript of the Uffenbach collection (now in Hamburg), cited by number", "certain", r"cod\. Uffenb\. \d")
add(M, "catal. Oppenh. ms.", "Oppenheim MS catalogue", "The manuscript part of the catalogue of David Oppenheim's library (catalogue 'ms.' = manuscripts), cited by folio and column", "probable", r"[Cc]atal(?:og)?\.?,? Oppenh\.? ms")
add(M, "Commentar ms. zum Pentateuch", "MS commentary on the Pentateuch", "Not identified: an unnamed manuscript commentary on the Pentateuch (portion Shelaḥ lekha); not identified", "guess", r"Commentar ms")
add(M, "Maase Rokeach ms.", "MS *Ma'aseh Rokeaḥ*", "Uncertain: Ma'aseh Rokeaḥ, in manuscript; perhaps a work connected with Eleazar of Worms (Rokeaḥ). Not identified with certainty", "guess", r"Maase Rokeach")

# ---------- GENERAL ----------
G = "general"
add(G, "f.", "fol.", "folio (leaf) of a book or manuscript, followed by side or column a, b, c, d; for the Babylonian Talmud the leaf of the standard pagination", "certain", r"\bf\. ?\d")
add(G, "S.", "p.", "Seite = page (German-language works)", "certain", r"\bS\. ?\d")
add(G, "p.", "p.", "pagina = page (Latin, French and other works)", "certain", r"\bp\. ?[\dX]")
add(G, "N.", "no.", "Nummer = number (of a responsum, document, codex)", "certain", r"\bN\. ?\d")
add(G, "Th.", "part", "Theil = part (of a work in several parts)", "certain", r"\bTh\. ?\d")
add(G, "t.", "vol.", "tomus = volume", "certain", r"\bt\. ?\d")
add(G, "B.", "vol.", "Band = volume; in Hertzog's chronicle Buch = book", "certain", r"\bB\. ?\d")
add(G, "ib.", "ibid.", "ibidem = in the same place (same work as the preceding reference)", "certain", r"\bib(?:id)?\.", ["ibid."])
add(G, "l. l.", "loc. cit.", "loco laudato = in the place cited (work already cited)", "certain", r"\bl\. l\.")
add(G, "a. a. O.", "loc. cit.", "am angeführten Ort = in the place cited (work already cited)", "certain", r"(?:\ba\. ?)?a\. O\.", ["a. O."])
add(G, "A.", "year", "anno = in the year (date of a document or person, CE)", "certain", r"\bA\. ?\d{3,4}")
add(G, "J.", "year", "Jahr = year (in date ranges of epochs: 'J. 330-40 v. Chr.')", "certain", r"\bJ\. \d")
add(G, "v. Chr.", "BCE", "vor Christus = before the Common Era", "certain", r"v\. Chr\.")
add(G, "s.", "see", "siehe = see", "certain", r"(?<![\w.])s\. (?!v\.)(?!w\.)")
add(G, "s. v.", "s.v.", "sub voce = under the word (entry of a dictionary or catalogue)", "certain", r"\bs\. v\.")
add(G, "vgl.", "cf.", "vergleiche = compare", "certain", r"\b[Vv]gl\.")
add(G, "cf.", "cf.", "confer = compare (Latin form, rare)", "certain", r"\bcf\.")
add(G, "st.", "for", "statt = instead of (the original form of a name)", "certain", r"\bst\. ?[A-ZÄÖÜ]")
add(G, "rad.", "root", "radix = (Hebrew/Aramaic) root", "certain", r"\brad\.")
add(G, "ms.", "MS", "manuscriptum = manuscript", "certain", r"\bms\.")
add(G, "cod.", "MS", "codex = manuscript; codd. = manuscripts", "certain", r"\bcodd?\.", ["codd."])
add(G, "Edd.", "editions", "editiones = the printed editions (as against a correct reading)", "certain", r"\bEdd\.")
add(G, "ed.", "ed.", "editio = edition (place or year of the edition), or edited by", "certain", r"\bed\. ")
add(G, "jerus.", "Jerusalem Talmud", "jerusalemitanus = Jerusalem (Palestinian) Talmud, cited by tractate, chapter and halakhah, sometimes with folio", "certain", r"\bjerus[.,]")
add(G, "c.", "ch.", "caput = chapter", "certain", r"\bc\. ?\d")
add(G, "Cap.", "ch.", "Capitel = chapter", "certain", r"\bCap\. ?\d")
add(G, "Abschn.", "sec.", "Abschnitt = section (part)", "certain", r"Abschn\.")
add(G, "§.", "§", "paragraph", "certain", r"§")
add(G, "Col.", "col.", "column", "certain", r"\bCol\. ?\d")
add(G, "Forts.", "continuation", "Fortsetzung = continuation (the continuations of Schudt's part 4)", "certain", r"Forts[.,]")
add(G, "Abth.", "section", "Abtheilung = section, division", "certain", r"Abth\.")
add(G, "Anhang", "appendix", "Anhang = appendix (of Schudt's work)", "certain", r"Anhang")
add(G, "l.", "bk.", "liber = book (of an ancient or medieval work)", "certain", r"\bl\. \d")
add(G, "ep.", "ep.", "epistola = letter", "certain", r"\bep\. ?\d")
add(G, "V.", "v.", "Vers = verse", "certain", r"\bV\. \d")
add(G, "Anf.", "beginning", "Anfang = at the beginning (of a chapter, section or book)", "certain", r"\bAnf(?:\.|ang\b)", ["Anfang"])
add(G, "Ende", "end", "at the end (of a chapter, tractate or book)", "certain", r"\bEnde\b")
add(G, "oben", "top", "at the top (of a page or column); also 'see above'", "certain", r"\boben\b")
add(G, "unt.", "bottom", "unten = at the bottom (of a page or column)", "certain", r"\bunt(?:\.|en\b)", ["unten"])
add(G, "Anm.", "n.", "Anmerkung = note", "certain", r"Anm(?:\.|erkung)", ["Anmerkung"])
add(G, "Vorrede", "preface", "preface (of a book or edition)", "certain", r"Vorrede")
add(G, "u. ff.", "ff.", "und folgende = and the following (pages)", "certain", r"u\. ff\.")
add(G, "ff.", "ff.", "folgende = and the following (pages)", "certain", r"(?<!u\. )\bff\.")
add(G, "sqq.", "ff.", "sequentes = and the following (pages)", "certain", r"sqq\.")
add(G, "RGA.", "Responsa", "Rechtsgutachten = responsa (also 'RgA.', 'Rechtsg.')", "certain", r"\bR[Gg]A\.|Rechtsg(?:\.|utachten)", ["RgA.", "Rechtsg."])
add(G, "d. i.", "i.e.", "das ist = that is", "certain", r"\bd\. ?i\.")
add(G, "ultim.", "last", "ultimum = the last (section)", "certain", r"ultim\.")
add(G, "Jahrg.", "vol.", "Jahrgang = annual volume (of a periodical)", "certain", r"Jahrg\.")

GROUPS = ["bible", "rabbinic", "ancient", "responsa", "chronicles", "scholars", "manuscripts", "general"]
out = []
zero = []
for e in E:
    cnt, first = stat(e["rx"])
    if cnt == 0:
        zero.append(e["zunz"])
    d = {"zunz": e["zunz"]}
    if e["variants"]:
        d["variants"] = e["variants"]
    d.update({"en": e["en"], "full": e["full"], "group": e["group"], "basis": e["basis"], "count": cnt, "first": first})
    out.append(d)

out.sort(key=lambda d: (GROUPS.index(d["group"]), d["zunz"].lower().lstrip("123 ").replace("ä", "a").replace("ö", "o").replace("ü", "u")))
print("ZERO:", zero)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
from collections import Counter
print("entries", len(out))
print(Counter(d["group"] for d in out))
print(Counter(d["basis"] for d in out))
for d in out:
    print(d["group"][:4], d["count"], d["first"], d["zunz"])
