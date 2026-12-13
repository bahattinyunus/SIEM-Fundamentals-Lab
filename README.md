# 🛡️ SIEM Fundamentals & SOC Operations Lab

Bu depo, Siber Güvenlik Operasyon Merkezlerinin (SOC) kalbi olan **SIEM (Security Information and Event Management)** teknolojisini anlamak, yapılandırmak ve analiz yeteneklerini geliştirmek isteyenler için hazırlanmış bir eğitim rehberidir.

## 🎯 Proje Amacı
Modern siber tehditlerin tespit edilmesinde kritik rol oynayan log yönetimi, korelasyon kuralları ve olay müdahale süreçlerini teorik ve pratik temellerde ele almaktır.

---

## 🔍 SIEM Nedir? (Security Information and Event Management)
SIEM, bir kurumun ağındaki tüm cihazlardan (sunucular, ağ cihazları, uç noktalar vb.) gelen verileri tek bir merkezde toplayan, anlamlandıran ve şüpheli durumlarda alarm üreten bir sistemdir.

**Temel Fonksiyonları:**
- **Veri Toplama (Aggregation):** Dağınık haldeki logları bir araya getirir.
- **Normalleştirme (Normalization):** Farklı formatlardaki logları ortak bir dile çevirir.
- **Korelasyon (Correlation):** Birbiriyle ilgisiz görünen olaylar arasındaki bağı kurarak saldırıyı tespit eder (Örn: 5 başarısız giriş denemesinden sonra gelen 1 başarılı giriş).
- **Raporlama & Uyumluluk:** KVKK, ISO 27001 gibi standartlar için veri sağlar.

---

## 💡 SIEM vs. SOAR: Fark Nedir?

SOC süreçlerinde en çok karıştırılan iki kavram arasındaki farkı bir senaryo üzerinden anlayalım:

| Özellik | SIEM (Göz) | SOAR (El) |
| :--- | :--- | :--- |
| **Görevi** | Tespit Etme & Analiz | Müdahale & Otomasyon |
| **Odak Noktası** | "Ne oldu?" (Log Analizi) | "Ne yapmalıyız?" (İş Akışı) |
| **Aksiyon** | Alarm üretir, analisti uyarır. | Playbook'lar ile otomatik aksiyon alır. |
| **Örnek** | Brute-force saldırısını tespit eder. | Saldırgan IP'yi Firewall'da engeller. |

**Özetle:** SIEM bir **Dedektif** gibi kanıtları toplar ve suçu teşhis eder; SOAR ise bir **Operasyon Timi** gibi verilen talimatlar doğrultusunda suçluya müdahale eder.

---

## 🛠️ Popüler SIEM Çözümleri
Eğitim sürecinde inceleyebileceğiniz bazı araçlar:
- **Açık Kaynak:** Elastic Security (ELK), Wazuh.
- **Kurumsal:** Splunk, IBM QRadar, Microsoft Sentinel.

---

## 📂 Proje Yapısı (Project Structure)
Laboratuvar ortamını oluşturan temel bileşenler:

- **`logs/`**: Simüle edilmiş ham log dosyaları (auth.log, access.log).
- **`scripts/`**: Log üretim ve saldırı simülasyon scriptleri.
- **`infrastructure/`**: Docker tabanlı SIEM kurulum (ELK Stack) dosyaları.
- **`01-05/`**: Eğitim müfredatına ait teorik ve pratik dokümanlar.

---

## 🚀 Hızlı Başlangıç (Quick Start)
Laboratuvarı ayağa kaldırmak için şu adımları izleyin:

1. **Log Simülatörünü Çalıştırın:**
   ```bash
   python scripts/log_simulator.py
   ```
   *Bu komut `logs/` dizini altında taze güvenlik olayları üretir.*

2. **SIEM Altyapısını Başlatın (Docker Gereklidir):**
   ```bash
   cd infrastructure
   docker-compose up -d
   ```
   *Elasticsearch, Logstash ve Kibana servisleri hazır hale gelecektir.*

---

## 🧪 Laboratuvar Deneyleri (Lab Experiments)

### Deney 1: Brute-Force Saldırı Analizi
**Hedef:** Başarısız giriş denemelerini tespit edip bir korelasyon kuralı oluşturmak.

1. `scripts/log_simulator.py` üzerinden bir brute-force saldırısı simüle edin.
2. `logs/auth.log` dosyasını inceleyerek saldırgan IP'sini tespit edin.
3. SIEM üzerinde (veya manuel olarak) "1 dakika içinde 5'ten fazla başarısız giriş" alarmı kurgulayın.

---

## 🏢 SOC Operasyonları ve Rolleri
Bir SOC (Security Operations Center) ekibi genellikle katmanlı bir yapıdadır:

1.  **Tier 1 (Triage Analisti):** Alarmları izler, gerçek saldırıları yanlış alarmlardan (false positive) ayırt eder.
2.  **Tier 2 (Olay Müdahale Uzmanı):** Doğrulanmış saldırıları derinlemesine inceler, tehdidi izole eder ve temizler.
3.  **Tier 3 (Tehdit Avcısı / Hunter):** SIEM'in yakalayamadığı gizli tehditleri bulmak için proaktif olarak sistemleri tarar.

---

## 🏗️ Detection Engineering (Tespit Mühendisliği)
Saldırıları tespit etmek sadece SIEM kurmakla bitmez. Tehditleri kodla ifade etmek gerekir:

-   **Sigma Rules:** SIEM sisteminden bağımsız ortak kural formatı.
-   **YARA:** Dosya ve bellek tabanlı zararlı yazılım tespiti.

---

## 🚑 Olay Müdahale (Incident Response) Akışı
Bir siber olay anında takip edilen standart adımlar (SANS PICERL):
1. **Preparation** | 2. **Identification** | 3. **Containment** | 4. **Eradication** | 5. **Recovery** | 6. **Lessons Learned**

---

## 🗺️ SOC Analisti Yol Haritası (Roadmap)
- [ ] **Networking:** TCP/IP, DNS, HTTP öğren.
- [ ] **OS Fundamentals:** Linux/Windows CLI öğren.
- [ ] **Log Analizi:** Wireshark ve Event Viewer kullan.
- [ ] **SIEM Pratiği:** Kendi SIEM laboratuvarını yönet.

---

## 📖 Eğitim Müfredatı (Repo İçeriği)
1. **[Bölüm 1: Log Kaynakları ve Protokoller](./01-Log-Kaynaklari-ve-Protokoller/README.md)**
2. **[Bölüm 2: Log Normalleştirme ve Ayrıştırma](./02-Log-Normallestirme-ve-Ayristirma/README.md)**
3. **[Bölüm 3: Korelasyon Kuralı Yazma](./03-Korelasyon-Kurali-Yazma/README.md)**
4. **[Bölüm 4: Tehdit İstihbaratı ve IOC](./04-Tehdit-Istihbarati-ve-IOC-Entegrasyonu/README.md)**
5. **[Bölüm 5: Dashboards ve Görselleştirme](./05-Dashboards-ve-Gorsellestirme/README.md)**

---

## 🤝 Katkıda Bulunma
Katkı sunmak için *pull request* gönderebilirsiniz.

---
**Prepared by:** [Bahattin Yunus Çetin](https://github.com/Yunus-Cetin)  
*Founder of Anka Silicon Dynamics | AI & Industrial Optimization*

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>SIEM Fundamentals Lab — SİBER GÜVENLİK</h3>

<p>
  <i>Dijital güvenlik, dayanıklılık ve stratejik teknoloji odağında geliştirilen çalışma.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/SIEM-Fundamentals-Lab#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-S%C4%B0BER%20G%C3%9CVENL%C4%B0K-C8102E?style=for-the-badge" alt="PROJECT FOCUS: SİBER GÜVENLİK" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/SIEM-Fundamentals-Lab#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
