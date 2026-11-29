from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree

WORK = Path(r"C:\Users\merde\OneDrive\Desktop\HubRobotic")
SOURCE = WORK / "Rapor-WebTasarimi.docx"
OUTPUT = WORK / "Rapor-WebTasarimi-Tamamlandi-v2.docx"
TEMP_OUTPUT = WORK / "tmp" / "report-template" / "report-rebuild.docx"
DOC_PART = "word/document.xml"

W_URI = "http://purl.oclc.org/ooxml/wordprocessingml/main"
W = "{" + W_URI + "}"
NS = {"w": W_URI}
XML_SPACE = "http://www.w3.org/XML/1998/namespace"

with ZipFile(SOURCE, "r") as source_zip:
    original_xml = source_zip.read(DOC_PART)
    root = etree.fromstring(original_xml)
    body = root.find(".//" + W + "body")
    paragraphs = [child for child in body if child.tag == W + "p"]

    def paragraph_style(paragraph):
        p_style = paragraph.find(W + "pPr/" + W + "pStyle")
        return p_style.get(W + "val") if p_style is not None else ""

    def set_style(paragraph, style_id):
        ppr = paragraph.find(W + "pPr")
        if ppr is None:
            ppr = etree.Element(W + "pPr")
            paragraph.insert(0, ppr)
        p_style = ppr.find(W + "pStyle")
        if p_style is None:
            p_style = etree.Element(W + "pStyle")
            ppr.insert(0, p_style)
        p_style.set(W + "val", style_id)

    def first_run_properties(paragraph, position=0):
        runs = paragraph.findall(W + "r")
        if not runs:
            return None
        run = runs[min(position, len(runs) - 1)]
        props = run.find(W + "rPr")
        return deepcopy(props) if props is not None else None

    def clear_runs(paragraph):
        ppr = paragraph.find(W + "pPr")
        for child in list(paragraph):
            if child is not ppr:
                paragraph.remove(child)

    def append_run(paragraph, text, run_props=None, line_break=False):
        run = etree.SubElement(paragraph, W + "r")
        if run_props is not None:
            run.append(deepcopy(run_props))
        if text:
            text_node = etree.SubElement(run, W + "t")
            text_node.text = text
            if text[:1].isspace() or text[-1:].isspace():
                text_node.set("{" + XML_SPACE + "}space", "preserve")
        if line_break:
            etree.SubElement(run, W + "br")

    def set_text(index, text, style=None, line_breaks=False):
        paragraph = paragraphs[index]
        rpr = first_run_properties(paragraph)
        clear_runs(paragraph)
        if style:
            set_style(paragraph, style)
        if line_breaks:
            lines = text.split("\n")
            for i, line in enumerate(lines):
                append_run(paragraph, line, rpr, i < len(lines) - 1)
        else:
            append_run(paragraph, text, rpr)

    def set_run_in_text(index, prefix, text):
        paragraph = paragraphs[index]
        prefix_props = first_run_properties(paragraph, 0)
        body_props = first_run_properties(paragraph, 1)
        clear_runs(paragraph)
        append_run(paragraph, prefix, prefix_props)
        append_run(paragraph, text, body_props)

    content = {
        0: ("HubRobotic Robotik Eğitim Platformu", "papertitle"),
        4: ("Meryem Demir\nWeb Tasarımı ve Programlama Dersi\nKocaeli Üniversitesi, Kocaeli, Türkiye\nÖğrenci No: 241307039", "Author"),
        12: ("Giriş", "Heading1"),
        13: ("Web Tasarımı ve Programlama Dersi kapsamında geliştirilen HubRobotic, robotik eğitimlerini ve eğitim kitlerini aynı sitede tanıtmak amacıyla hazırlanmıştır. Proje; ziyaretçilerin atölye, ürün, duyuru ve iletişim bilgilerine ulaşmasını, yöneticinin ise içerikleri tarayıcı üzerinden düzenleyebilmesini hedefler. Çok sayfalı yapı, ders isterlerindeki kurumsal sayfaları, ürün tanıtımını, haber alanını ve yönetim ekranını bir arada sunar. Site statik HTML, CSS ve JavaScript dosyalarıyla hazırlanmış ve GitHub Pages üzerinde yayımlanmıştır.", "BodyText"),
        14: ("Gereksinimler ve Tasarım", "Heading1"),
        15: ("Şablon seçimi ve uyarlama", "Heading2"),
        16: ("Başlangıç taslağı olarak Businessbox çok sayfalı Bootstrap 4 şablonu seçilmiştir. Şablonun sayfa düzeni korunurken renk paleti, gezinme menüsü, ürün içerikleri, duyuru bileşenleri ve yönetim ekranı HubRobotic senaryosuna göre düzenlenmiştir. Kaynak şablon bağlantısı raporun kaynakça bölümünde verilmiştir; şablon bilgisi dersin ortak proje listesinde de yer almaktadır.", "BodyText"),
        17: ("Sayfa yapısı", "Heading2"),
        18: ("Herkese açık bölümde ana sayfa, hakkımızda, eğitmen kadrosu, atölyeler ve eğitimler, kit mağazası, ürün ayrıntısı, sepet, duyurular, öğrenci projeleri, sık sorulan sorular ve iletişim sayfaları bulunur. Üst menü ve altbilgi bu sayfalarda aynı sırayı ve bağlantı adlarını kullanır. Kurumsal menüsünde hakkımızda, misyon ve vizyon, birimler, eğitmenler ve SSS bağlantıları; mağaza menüsünde tüm kitler ve öne çıkan kit bağlantıları yer alır.", "BodyText"),
        19: ("Uygulama", "Heading1"),
        20: ("Sayfalar Bootstrap 4 ızgara sistemi ve mevcut şablon bileşenleri üzerine kurulmuştur. Ortak görünümde lacivert, camgöbeği ve turuncu renkler kullanılır. Ürün görselleri ürün adlarıyla eşleştirilmiş; ana sayfadaki öne çıkan ürünlerden ayrıntı sayfalarına bağlantı verilmiştir. İçerik, robotik eğitim ve donanım geliştirme teması etrafında düzenlenmiştir.", "BodyText"),
        21: ("Tema düğmesi açık ve karanlık görünüm arasında geçiş yapar. Seçim tarayıcıda saklanır ve diğer sayfalarda da uygulanır. Ortak CSS kuralları menü tipografisini, başlıkları, fiyatları, tabloları ve form alanlarını iki görünümde okunabilir tutar. Dar ekranlarda gezinme menüsü açılır düğmeye dönüşür; içerik Bootstrap sütunlarıyla yeniden yerleşir.", "BodyText"),
        22: ("Ürün kataloğu ve sepet", "Heading2"),
        23: ("Kit mağazasında ürün kartları, ürün adı, kısa açıklama, fiyat ve ayrıntı bağlantısı gösterilir. Ürün ayrıntı sayfası seçilen ürün bilgisini ve görselini sunar. Sepete eklenen ürünler localStorage alanında tutulur; sepet sayfasında ürün adı, fiyat, adet, ara toplam, vergi ve genel toplam görüntülenir. Kullanıcı adetleri değiştirebilir veya ürünü sepetten kaldırabilir.", "BodyText"),
        24: ("Duyuru ve yönetim alanı", "Heading2"),
        25: ("Yönetim panelinde atölye, donanım kiti ve duyuru içerikleri için düzenleme alanları bulunur. Duyurulara başlık, tarih, kategori, özet, ayrıntı metni ve görsel, PDF ya da Word eki girilebilir. Haber kartları ayrıntı penceresine açılır ve duyuru sayfasında tarihe göre listelenir. Grafik ekranı proje kapsamında örnek istatistikleri görselleştirir.", "BodyText"),
        26: ("Yönetim ekranı sunucu tarafı kod kullanmaz. Eklenen içerikler ve dosyalar tarayıcının localStorage alanında saklanır; bu nedenle yalnızca aynı tarayıcıda görüntülenebilir ve cihazlar arasında eşitlenmez. Yönetim paneli bu sınırı arayüzde açıkça belirtir. Gerçek çok kullanıcılı yayın için sunucu veya ortak veri hizmeti gerekir.", "BodyText"),
        27: ("Ana sayfada beş örnek duyuru gösterilir; her karttan ayrıntı penceresi açılır. Yönetim panelinden eklenen duyurular aynı tarayıcıda web sayfasındaki listeye yansır. Ana sayfa istatistikleri gösterim amaçlıdır ve gerçek öğrenci, kit veya memnuniyet ölçümü olarak sunulmaz.", "BodyText"),
        30: ("İletişim ve kullanılabilirlik", "Heading2"),
        31: ("İletişim sayfasında konum haritası ile ad, e-posta, konu ve mesaj alanlarını içeren bir form bulunur. Form sunucuya kayıt yapmaz; gönderim işlemi kullanıcının e-posta uygulamasında bir taslak açar. Bu yöntem sunucu kodu gerektirmeyen ders projesi için kullanılmıştır.", "BodyText"),
        32: ("Formdaki alıcı adresi bilgi@hubrobotic.com biçiminde örnek olarak yazılmıştır; çalışır bir posta kutusu olduğu doğrulanmamıştır. Gerçek başvuruların ulaşması için bu adresin proje sahibinin izlediği geçerli bir adresle değiştirilmesi gerekir. E-posta uygulaması açıldıktan sonra kullanıcı mesajı ayrıca gönderir.", "BodyText"),
        34: ("Bağlantı metinleri, form etiketleri, tema düğmesi açıklamaları ve harita başlığı erişilebilir kullanım için düzenlenmiştir. Ürün görsellerine açıklayıcı alternatif metin eklenmiştir. Menü öğelerinin adı ve konumu sayfalar arasında sabit tutulmuş, yalnızca etkin sayfa bağlantısı işaretlenmiştir.", "BodyText"),
        35: ("Doğrulama", "Heading2"),
        36: ("On bir herkese açık sayfada ortak menü başlıkları ve bağlantı hedefleri karşılaştırıldı.", "bulletlist"),
        37: ("Herkese açık ve yönetim HTML dosyalarındaki yerel dosya bağlantıları tarandı.", "bulletlist"),
        38: ("Sayfa içi ve bağlı JavaScript bloklarının sözdizimi denetlendi.", "bulletlist"),
        39: ("GitHub Pages üzerindeki ana sayfa ve sepet sayfası açılarak ortak üstbilgi ve temel içerik görünümü incelendi.", "bulletlist"),
        40: ("Ürün kataloğu, haber ve yönetim özellikleri kaynak kodu üzerinden gözden geçirildi.", "bulletlist"),
        47: ("Statik kontrollerde yerel bağlantılar veya JavaScript sözdizimi açısından hata bulunmadı. Tarayıcı incelemesinde canlı adresin açıldığı ve ortak menünün sayfalarda yüklendiği görüldü. Sepet tablosunun başlık arka planı için son bir stil düzeltmesi yerel çalışma kopyasına eklendi; bu rapor hazırlanırken GitHub Pages sürümüne henüz taşınmamıştı.", "BodyText"),
        48: ("Bulgular", "Heading1"),
        49: ("Ortak gezinme yapısı ve tema dosyası, sayfalar arasındaki yazı biçimi ve renk farklılıklarını azaltır. Ürün görsellerinin ürün adlarıyla eşleştirilmesi mağaza ve ürün ayrıntı sayfalarında tutarlılık sağlar. Sepetin tarayıcı depolamasıyla çalışması sayfalar arası ürün aktarımına olanak verir; ancak veriyi sunucuya göndermediği için gerçek sipariş kaydı oluşturmaz.", "BodyText"),
        50: ("Düzeltilen sorunlar", "Heading2"),
        51: ("Geliştirme sırasında sayfalar arasında menü yazı tipi ve bağlantı adlarının değişmesi, karanlık temada bazı metinlerin arka planla düşük kontrast oluşturması ve sepet içeriğinin sayfalar arasında tutarsız görünmesi ele alındı. Ortak CSS ve JavaScript dosyaları kullanılarak tema ve menü davranışları merkezileştirildi.", "BodyText"),
        52: ("Tema ve tablo okunabilirliği", "Heading2"),
        53: ("Karanlık ve açık mod renkleri ürün kartları, fiyatlar, karşılaştırma tabloları, formlar ve grafikler için düzenlendi. Sepet tablosundaki beyaz başlık yazılarının görünmesi için lacivert arka plan kuralı eklendi. Bu son düzeltme yerel dosyada bulunur ve canlıya almak için yeniden yayımlanmalıdır.", "BodyText"),
        54: ("Sepet ve sipariş akışı", "Heading2"),
        55: ("Ürün ekleme, adet değiştirme ve silme işlemleri aynı localStorage anahtarını kullanır. Siparişi Tamamla düğmesi sepet doluyken demo onay penceresi açar; gerçek ödeme alınmaz ve sipariş sunucuya kaydedilmez. Boş sepet durumunda düğme devre dışıdır.", "BodyText"),
        56: ("Bu nedenle proje bir eğitim demosu olarak değerlendirilmelidir. Yönetim verilerinin kalıcı ve ortak olması, form mesajlarının otomatik teslim edilmesi ve çevrim içi ödeme için sunucu veya uygun harici servis gerekir. Bu işlevler mevcut statik yayın kapsamına dahil değildir.", "BodyText"),
        58: ("Sınırlılıklar", "Heading2"),
        59: ("localStorage yalnızca aynı tarayıcı ve cihazda ortak kullanılır. Tarayıcı verileri silinirse sepet ve yönetim içeriği kaybolabilir. GitHub Pages bu projede statik dosyaları yayımlar; sunucu tarafında kullanıcı hesabı, veri tabanı veya sipariş işlemi çalıştırmaz.", "BodyText"),
        60: ("İletişim formundaki örnek alıcı adresinin gerçek posta kutusu olduğu doğrulanmadı. Site sahibinin herkese açık olmasını uygun gördüğü, düzenli kontrol edilen bir e-posta adresiyle değiştirilmesi gerekir. Kişisel adresin sitede yayımlanması istenmiyorsa proje için ayrı bir e-posta hesabı kullanılabilir.", "BodyText"),
        61: ("Ana sayfadaki sayısal göstergeler tanıtım amacıyla örnek değerlerdir. Gerçek ölçüm verisi bulunmadığından raporda bu değerler başarı sonucu olarak yorumlanmamıştır. Eğitmen ve öğrenci proje içerikleri de örnek senaryo olarak işaretlenmiştir.", "BodyText"),
        62: ("Sonuç", "Heading1"),
        63: ("HubRobotic, ders isterlerindeki çok sayfalı kurumsal tanıtım, ürün kataloğu, sepet, duyuru, yönetim ve grafik bileşenlerini bir araya getiren yayımlanmış bir ön yüz projesidir. Businessbox şablonu korunarak siteye uygun sayfa adları, ürün içerikleri, tema düzeni ve istemci tarafı işlevler eklenmiştir. Sonraki teslim öncesinde sepet başlığına ilişkin yerel CSS düzeltmesinin GitHub Pages’e aktarılması ve iletişim adresinin geçerli bir alıcıyla güncellenmesi gerekir.", "BodyText"),
        68: ("Canlı yayın adresi: https://meryemdemir00.github.io/HubRobotic/", "BodyText"),
        71: ("Kaynaklar", "Heading5"),
        77: ("Kocaeli Üniversitesi, “Web Tasarımı Dersi Proje İsterleri,” 2026–2027, ders dokümanı.", "references"),
        78: ("ThemeWagon, “Businessbox – Multi-page Bootstrap 4 Business Template.” [Çevrim içi]. Erişim: https://themewagon.github.io/businessbox/ (29 Kasım 2026).", "references"),
        79: ("M. Demir, “HubRobotic.” GitHub Pages. [Çevrim içi]. Erişim: https://meryemdemir00.github.io/HubRobotic/ (29 Kasım 2026).", "references"),
    }

    # Keep paragraph-level section breaks while removing the IEEE sample prose and examples.
    keep_indices = set(content) | {3, 8, 9, 84}
    for index, (text, style) in content.items():
        if index in (10, 11):
            continue
        set_text(index, text, style, line_breaks=(index == 4))
    set_run_in_text(10, "Özet—", "Bu rapor, HubRobotic robotik eğitim web projesinin gereksinimlerini, sayfa yapısını ve istemci tarafı işlevlerini açıklar. Businessbox Bootstrap 4 taslağı, ortak gezinme ve tema düzeniyle yeniden ele alınmış; eğitim, kit mağazası, sepet, haber ve yönetim sayfaları hazırlanmıştır. Sepet ve içerik yönetimi tarayıcı depolamasını kullanır. GitHub Pages üzerinden yayımlanan site sunucu tarafı kod içermez. Yapılan statik kontroller ve tarayıcı incelemesi proje sayfalarının bağlantı ve görünüm tutarlılığını değerlendirmiştir. Gerçek e-posta teslimi, ortak yönetim verisi ve ödeme akışı için ayrıca çalışan bir alıcı adresi veya sunucu hizmeti gerekir.")
    set_run_in_text(11, "Anahtar kelimeler—", "web tasarımı, robotik eğitim, Bootstrap 4, istemci tarafı yönetim, GitHub Pages")

    # A single author is used. Adapt its column section, while retaining the
    # following source section's original columns so the abstract flows on page 1.
    ppr = paragraphs[8].find(W + "pPr")
    sect = ppr.find(W + "sectPr") if ppr is not None else None
    cols = sect.find(W + "cols") if sect is not None else None
    if cols is not None:
        cols.set(W + "num", "1")

    # Paragraph 84 owns a section boundary but contains only IEEE template text.
    clear_runs(paragraphs[84])

    for child in list(body):
        if child.tag == W + "p":
            index = paragraphs.index(child)
            if index not in keep_indices:
                body.remove(child)
        elif child.tag == W + "tbl":
            body.remove(child)

    # Remove the template's own abstract example marker and keep only the authored run text.
    document_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)

    footer_root = etree.fromstring(source_zip.read("word/footer1.xml"))
    for text_node in footer_root.iter(W + "t"):
        text_node.text = ""
    footer_xml = etree.tostring(footer_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    core_root = etree.fromstring(source_zip.read("docProps/core.xml"))
    CORE = "{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}"
    DC = "{http://purl.org/dc/elements/1.1/}"
    core_root.find(DC + "title").text = "HubRobotic Robotik Eğitim Platformu"
    core_root.find(DC + "subject").text = "Web Tasarımı ve Programlama Dersi Projesi"
    core_root.find(DC + "creator").text = "Meryem Demir"
    core_root.find(CORE + "lastModifiedBy").text = "Meryem Demir"
    core_xml = etree.tostring(core_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    with ZipFile(TEMP_OUTPUT, "w", ZIP_DEFLATED) as output_zip:
        for info in source_zip.infolist():
            if info.filename == DOC_PART:
                data = document_xml
            elif info.filename == "word/footer1.xml":
                data = footer_xml
            elif info.filename == "docProps/core.xml":
                data = core_xml
            else:
                data = source_zip.read(info.filename)
            output_zip.writestr(info, data)

TEMP_OUTPUT.replace(OUTPUT)
print(f"Created {OUTPUT}")
