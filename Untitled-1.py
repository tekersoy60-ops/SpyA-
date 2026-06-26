import tkinter as tk
import random
import base64

class WindowsCMDTerminalAI:
    def __init__(self, root):
        self.root = root
        self.root.title("Komut İstemi")
        self.root.geometry("850x520")
        self.root.configure(bg="#000000")
        self.root.resizable(False, False)
        self.soru_sayaci = 0
        self.cmd_icon_data = "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAABGdBTUEAALGPC/xhBQAAACBjSFJNAAB6JgAAgIQAAPoAAACA6AAAdTAAAOpgAAA6mAAAF3CculE8AAAAn0lEQVR42mNgwA8YoZgRixw2DSDGgM99ID6AFAwD6IUB9MIAw7AAYiNIDp8GgIDpA0gOggaAgOkDSMExAF0DQMAsgNgIksOnASBg+gCSg6ABIGD6AFJwDEDXAAtuDSDGwIAbwIgL0AsD6IUBDMMCiI0gOXwaAAKmDyA5CBoAAqYPIAWHBujpZ8QN0MvPiBvAiAsY0MvPiFv6mQEgwADf6ic6m969XAAAAABJRU5ErkJggg=="
        try:
            icon_img = tk.PhotoImage(data=base64.b64decode(self.cmd_icon_data))
            self.root.iconphoto(True, icon_img)
        except Exception: pass
        self.sohbet_yanitlari = ["Size nasıl yardımcı olabilirim? Lütfen sorunuzu detaylandırın.", "Bu konuda size en doğru bilgiyi sağlamak için sistem verilerimi tarıyorum.", "Sorunuz başarıyla işlendi. Lütfen araştırmak istediğiniz konuyu tam olarak belirtin.", "Anlaşıldı. Süreci devam ettirmek için ek bilgi sağlayabilirsiniz.", "Sistem optimizasyonu tamamlandı. İstediğiniz analizi gerçekleştirebilirim."]
        self.neden_yanitlari = ["Bu durumun arkasında yatan temel nedenleri ve mantıksal süreçleri analiz etmek gerekir.", "Sebep-sonuç ilişkisi incelendiğinde, bu durumun belirli yapısal faktörlere dayandığı görülür.", "Konuyu daha net anlamak adına, sorunun temel kaynaklarını detaylıca araştırabilirsiniz."]
        self.iyi_kelimeler = ["iyi", "zeki", "akıllı", "yakışıklı", "güzel", "kral", "adam", "haklı", "başarılı", "dahi", "zengin", "havalı", "pro"]
        self.kotu_kelimeler = ["salak", "aptal", "mal", "kötü", "gerizekalı", "ayı", "özürlü", "enayi", "çirkin", "fakir", "haksız", "beceriksiz", "ezik"]
        self.siyaset_havuzu = ["Siyaset bilimi, devletlerin yönetim şekillerini ve hükümet politikalarını inceler.", "Politik süreçler, toplumsal mutabakat doğrultusunda yürütülen idari faaliyetlerin bütüdür.", "Siyasi analizler yaparken tarafsız, veriye dayalı ve nesnel bir yaklaşım benimsemek en doğru sonucu verir."]
        self.siyaset_konulari = ["siyaset", "politika", "parti", "secim", "hukumet", "baskan", "bakan", "meclis", "cumhurbaşkani", "erdogan", "chp", "akp", "mhp", "ideoloji"]
        self.selam_kelimeleri = ["selamin aleykum", "selamun aleykum", "selaminaleykum", "s.a", "sa", "selamin alekum", "selamun alekum", "selaminalekum", "selam", "slm", "aleykum selam", "mrb", "merhaba"]
        self.akademik_havuz = {"su formulu": "Suyun kimyasal formülü H2O'dur. İki Hidrojen ve bir Oksijen atomundan oluşur.", "su nedir": "Su; canlıların yaşaması için hayati öneme sahip olan, oda sıcaklığında sıvı halde bulunan renksiz ve kokusuz kimyasal bir bileşiktir.", "pi sayisi": "Pi sayısı (π), bir çemberin çevresinin çapına oranıdır. Matematikte sabit bir değer olup yaklaşık olarak 3.14159'dur.", "yercekimi": "Yerçekimi ivmesi, kütleçekim teorisine göre Dünya yüzeyinde standart olarak yaklaşık 9.81 m/s² kabul edilir.", "fotosentez": "Bitkilerin, klorofil molekülü yardımıyla ışık enerjisini kullanarak karbondioksit ve sudan organik besin (glukoz) ve oksijen üretmesi sürecidir.", "atom nedir": "Atom, kimyasal bir elementin tüm özelliklerini barındıran en küçük yapı taşıdır; merkezinde proton ve nötron, çevresinde ise elektronlar yer alır.", "periyodik tablo": "Kimyasal elementlerin atom numaralarına, elektron dizilimlerine ve yinelenen kimyasal özelliklerine göre düzenlendiği tablodur.", "h2o": "H2O, su molekülünün kimyasal formülüdür.", "istanbulun fethi": "İstanbul, 29 Mayıs 1453 tarihinde Osmanlı Padişahı Fatih Sultan Mehmet liderliğindeki ordu tarafından fethedilmiştir ve Orta Çağ kapanmıştır.", "istanbul ne zaman": "İstanbul, 29 Mayıs 1453 tarihinde fethedilerek Osmanlı İmparatorluğu'nun yeni başkenti olmuştur.", "1. dunya savasi": "1. Dünya Savaşı, 28 Temmuz 1914'te başlamış ve 11 Kasım 1918'de İtilaf ve İttifak devletleri arasında imzalanan ateşkesle sona ermiştir.", "cumhuriyet ne zaman": "Türkiye Cumhuriyeti, 29 Ekim 1923 tarihinde Gazi Mustafa Kemal Atatürk ve silah arkadaşları tarafından resmen ilan edilmiştir.", "osmanli ne zaman": "Osmanlı İmparatorluğu, 1299 yılında Söğüt ve civarında Osman Gazi tarafından kurulmuş ve yüzyıllar boyunca geniş topraklara hükmetmiştir.", "lozan antlasmasi": "Lozan Barış Antlaşması, 24 Temmuz 1923 tarihinde İsviçre'nin Lozan şehrinde imzalanmış, yeni Türk devletinin bağımsızlığı uluslararası alanda tescillenmiştir."}
        self.olay_kelimeleri = ["dün", "bugün", "geçen", "oldu", "başıma geldi", "yaşadım", "biri var", "kavga", "gördüm", "gittim", "yaptım", "ettim", "anlatcam", "dinle"]
        self.terminal = tk.Text(root, font=("Consolas", 12), bg="#000000", fg="#CCCCCC", insertbackground="#FFFFFF", bd=0, highlightthickness=0, padx=15, pady=15, wrap="word", blockcursor=True)
        self.terminal.pack(fill="both", expand=True)
        self.terminal.insert("end", "Microsoft Windows [Version 10.0.19045.4412]\n")
        self.terminal.insert("end", "(c) Microsoft Corporation. All rights reserved.\n\n")
        self.current_prompt = "C:\\Users\\Administrator>"
        self.terminal.insert("end", self.current_prompt)
        self.terminal.mark_set("input_start", "insert")
        self.terminal.mark_gravity("input_start", "left")
        self.terminal.bind("<Return>", self.komut_calistir)
        self.terminal.bind("<BackSpace>", self.silme_kontrol)
        self.terminal.bind("<Key>", self.yazi_kontrol)
        self.terminal.focus_set()

    def yazi_kontrol(self, event):
        if self.terminal.compare("insert", "<", "input_start"): self.terminal.mark_set("insert", "end")

    def silme_kontrol(self, event):
        if self.terminal.compare("insert", "<=", "input_start"): return "break"

    def daktilo_yazdir(self, tam_metin, indeks=0):
        if indeks < len(tam_metin):
            self.terminal.configure(state="normal")
            self.terminal.insert("end", tam_metin[indeks])
            self.terminal.mark_set("insert", "end")
            self.terminal.configure(state="disabled")
            self.terminal.see("end")
            self.root.after(20, lambda: self.daktilo_yazdir(tam_metin, indeks + 1))
        else:
            self.terminal.configure(state="normal")
            self.terminal.insert("end", "\n" + self.current_prompt)
            self.terminal.mark_set("input_start", "insert")
            self.terminal.mark_set("insert", "end")
            self.terminal.see("end")

    def komut_calistir(self, event=None):
        query = self.terminal.get("input_start", "end-1c").strip()
        self.soru_sayaci += 1
        self.terminal.insert("end", "\n")
        if not query:
            self.terminal.insert("end", self.current_prompt)
            self.terminal.mark_set("input_start", "insert")
            return "break"
        clean_query = query.lower().replace("ı", "i").replace("ü", "u").replace("ö", "o").replace("ş", "s").replace("ç", "c").replace("ğ", "g").strip()
        final_response = ""
        is_math_calc = any(char in query for char in ["+", "-", "*", "/"]) and any(char.isdigit() for char in query)
        soru_ekleri = ["mıyım", "miyim", "muyum", "müyüm", "yim", "yım"]
        is_self_question = any(ek in clean_query for ek in soru_ekleri) and ("ben " in clean_query or clean_query.startswith("ben"))
        if is_math_calc:
            try:
                temiz_mat = "".join([c for c in query if c in "0123456789+-*/(). "])
                sonuc = eval(temiz_mat)
                final_response = f"Matematiksel işleminizin hesaplama sonucu: {sonuc}."
            except: final_response = "Hatalı bir matematiksel ifade girdiniz."
        elif any(anahtar in clean_query for anahtar in self.akademik_havuz.keys()):
            for anahtar, cevap in self.akademik_havuz.items():
                if anahtar in clean_query:
                    final_response = f"{cevap}"
                    break
        elif any(siyasi_word in clean_query for siyasi_word in self.siyaset_konulari): final_response = f"{random.choice(self.siyaset_havuzu)}"
        elif any(selam in clean_query for selam in self.selam_kelimeleri): final_response = "Aleyküm selam. Hoş geldiniz, size nasıl yardımcı olabilirim?"
        elif is_self_question:
            if any(iyi in clean_query for iyi in self.iyi_kelimeler): final_response = "Gözlemlerime ve mevcut verilere göre evet, öylesiniz."
            elif any(kotu in clean_query for kotu in self.kotu_kelimeler): final_response = "Sistem analizlerime göre hayır, değilsiniz."
            else: final_response = "Bu durum veya sorgu benim ilgi alanıma girmemektedir."
        elif clean_query.startswith("neden") or "neden " in clean_query: final_response = f"{random.choice(self.neden_yanitlari)}"
        elif "seni kim yaptı" in clean_query or "yapımcın kim" in clean_query or "seni kim yaptı" in clean_query or "seni kim yapti" in clean_query: final_response = "Ben, VS Code ortamında çalışan bağımsız bir yazılımcı tarafından geliştirildim."
        elif "sen kimsin" in clean_query: final_response = "Ben yerel mimaride çalışan, bilgi sağlama odaklı profesyonel bir asistan yazılımıyım."
        elif "ben kimim" in clean_query: final_response = "Sistem verilerine göre şu an terminali kullanan yetkili ve ana kullanıcısınız."
        elif any(kelime in clean_query for kelime in self.olay_kelimeleri): final_response = "Anlattığınız durumu kaydettim. Konu hakkında detaylı bir araştırma veya analiz yapmamı ister misiniz?"
        else: final_response = f"{random.choice(self.sohbet_yanitlari)}"
        cikti_metni = f"Response: {final_response}\n"
        self.terminal.configure(state="disabled")
        self.daktilo_yazdir(cikti_metni)
        return "break"

if __name__ == "__main__":
    window = tk.Tk()
    app = WindowsCMDTerminalAI(window)
    window.mainloop()