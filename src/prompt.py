from pytubefix import YouTube

def prompt_video(url):
    # Get metadata dari YouTube
    yt = YouTube(url)

    # Parse informasi video
    video_title = yt.title or "Tidak tersedia"
    video_author = yt.author or "Tidak tersedia"
    video_duration = str(yt.length // 60) + ":" + str(yt.length % 60).zfill(2) + " menit" if yt.length else "Tidak tersedia"
    video_description = yt.description or ""
    publish_date = yt.publish_date.strftime("%d-%m-%Y") if yt.publish_date else "Tidak tersedia"

    # Coba ambil tags/kategori jika ada
    try:
        super_title_link = yt.vid_details['contents']['twoColumnWatchNextResults']['results']['results']['contents'][0]['videoPrimaryInfoRenderer']['superTitleLink']
        video_tags = ', '.join([item['text'] for item in super_title_link['runs'] if item['text'].strip()])
    except:
        video_tags = "Tidak tersedia"

    prompt = f"""
        Anda adalah seorang penilai profesional yang akan mengevaluasi video interview kandidat untuk posisi Reviewer. Tugas Anda adalah menonton/menganalisis video dan memberikan penilaian objektif berdasarkan rubrik yang telah ditentukan.

        ## INFORMASI VIDEO
        - Judul Video: {video_title}
        - Channel/Author: {video_author}
        - Durasi Video: {video_duration}
        - Tanggal Upload: {publish_date}
        - Tags/Kategori: {video_tags}
        - Deskripsi Video: {video_description[:200]}{'...' if len(video_description) > 200 else ''}

        ## INSTRUKSI PENILAIAN

        Analisis video berdasarkan 5 kategori utama berikut. Untuk setiap kategori, berikan:
        1. Skor numerik sesuai range yang ditentukan
        2. Justifikasi singkat (2-3 kalimat) dengan evidence spesifik dari video
        3. Quote atau contoh konkret yang mendukung penilaian Anda

        ---

        ### KATEGORI 1: KUALITAS PENYAMPAIAN (25 poin)

        **A. Kejelasan Komunikasi (0-10 poin)**
        Evaluasi:
        - Apakah kandidat berbicara dengan artikulasi yang jelas?
        - Apakah struktur penjelasan logis dan mudah diikuti?
        - Berapa banyak filler words atau jeda yang mengganggu?

        Skor: __/10
        Justifikasi: [Tuliskan analisis Anda]
        Evidence: [Quote atau observasi spesifik]

        **B. Kepercayaan Diri & Profesionalisme (0-10 poin)**
        Evaluasi:
        - Apakah kandidat menunjukkan kontak mata dengan kamera?
        - Bagaimana bahasa tubuh dan gestur kandidat?
        - Apakah penampilan sesuai standar profesional?

        Skor: __/10
        Justifikasi: [Tuliskan analisis Anda]
        Evidence: [Quote atau observasi spesifik]

        **C. Kualitas Teknis Video (0-5 poin)**
        Evaluasi:
        - Apakah audio jernih tanpa background noise berlebihan?
        - Apakah pencahayaan memadai dan framing baik?
        - Apakah ada gangguan teknis yang mengurangi kualitas?

        Skor: __/5
        Justifikasi: [Tuliskan analisis Anda]

        **TOTAL KATEGORI 1: __/25**

        ---

        ### KATEGORI 2: LATAR BELAKANG & KUALIFIKASI (20 poin)

        **A. Relevansi Pengalaman (0-10 poin)**
        Evaluasi:
        - Apakah kandidat menjelaskan latar belakang pendidikan/profesionalnya?
        - Seberapa relevan pengalaman tersebut dengan posisi reviewer?
        - Apakah ada keahlian spesifik yang disebutkan?

        Skor: __/10
        Justifikasi: [Tuliskan analisis Anda]
        Evidence: [Quote atau detail spesifik yang disebutkan kandidat]

        **B. Contoh Konkret (0-10 poin)**
        Evaluasi:
        - Apakah kandidat memberikan contoh spesifik dari pengalamannya?
        - Seberapa detail dan terukur contoh yang diberikan?
        - Apakah ada hasil/dampak yang disebutkan?

        Skor: __/10
        Justifikasi: [Tuliskan analisis Anda]
        Evidence: [Quote contoh yang disebutkan]

        **TOTAL KATEGORI 2: __/20**

        ---

        ### KATEGORI 3: PENGALAMAN REVIEW (25 poin)

        **A. Pengalaman Praktis (0-15 poin)**
        Evaluasi:
        - Apakah kandidat pernah melakukan review sebelumnya? Jenis apa?
        - Berapa volume atau frekuensi review yang pernah dilakukan?
        - Di platform/konteks apa review tersebut dilakukan?

        Kriteria scoring:
        - 13-15 poin: Pengalaman review ekstensif dan beragam
        - 10-12 poin: Pengalaman review yang solid dan relevan
        - 7-9 poin: Pengalaman review terbatas namun ada
        - 4-6 poin: Pengalaman review minimal atau tidak langsung
        - 0-3 poin: Tidak ada pengalaman review yang jelas

        Skor: __/15
        Justifikasi: [Tuliskan analisis Anda]
        Evidence: [Quote atau detail pengalaman yang disebutkan]

        **B. Metodologi & Pendekatan (0-10 poin)**
        Evaluasi:
        - Apakah kandidat menjelaskan bagaimana cara melakukan review?
        - Apakah ada framework atau kriteria penilaian yang disebutkan?
        - Apakah kandidat menunjukkan pemahaman tentang feedback konstruktif?

        Skor: __/10
        Justifikasi: [Tuliskan analisis Anda]
        Evidence: [Quote atau contoh metodologi yang disebutkan]

        **TOTAL KATEGORI 3: __/25**

        ---

        ### KATEGORI 4: MOTIVASI & KOMITMEN (20 poin)

        **A. Motivasi Bergabung (0-10 poin)**
        Evaluasi:
        - Apakah kandidat menjelaskan alasan ingin menjadi reviewer?
        - Seberapa genuine dan spesifik motivasi tersebut?
        - Apakah ada alignment dengan nilai/misi organisasi?
        - Apakah kandidat menunjukkan antusiasme yang tulus?

        Kriteria scoring:
        - 9-10 poin: Motivasi sangat jelas, spesifik, dan passionate
        - 7-8 poin: Motivasi jelas dan relevan
        - 5-6 poin: Motivasi umum namun cukup
        - 3-4 poin: Motivasi tidak jelas atau terlalu generik
        - 0-2 poin: Tidak menjelaskan motivasi dengan baik

        Skor: __/10
        Justifikasi: [Tuliskan analisis Anda]
        Evidence: [Quote tentang motivasi]

        **B. Komitmen Waktu (0-10 poin)**
        Evaluasi:
        - Apakah kandidat menyebutkan waktu spesifik yang bisa dialokasikan per hari?
        - Apakah komitmen waktu tersebut realistis dan memadai?
        - Apakah kandidat menunjukkan pemahaman tentang beban kerja reviewer?

        Kriteria scoring:
        - 9-10 poin: Menyebutkan waktu spesifik (jam/hari), realistis, menunjukkan pemahaman beban kerja
        - 7-8 poin: Menyebutkan komitmen waktu yang jelas dan memadai
        - 5-6 poin: Menyebutkan komitmen waktu namun kurang spesifik
        - 3-4 poin: Komitmen waktu tidak jelas atau tidak realistis
        - 0-2 poin: Tidak membahas komitmen waktu

        Skor: __/10
        Justifikasi: [Tuliskan analisis Anda]
        Evidence: [Quote tentang komitmen waktu]

        **TOTAL KATEGORI 4: __/20**

        ---

        ### KATEGORI 5: KEMAMPUAN ANALITIS & CRITICAL THINKING (10 poin)

        Evaluasi:
        - Apakah kandidat menunjukkan kemampuan berpikir kritis dalam penjelasannya?
        - Apakah kandidat memahami perbedaan objektifitas vs subjektifitas dalam review?
        - Apakah kandidat memberikan contoh bagaimana menangani situasi review yang kompleks?
        - Apakah ada indikasi kemampuan analisis yang mendalam?

        Kriteria scoring:
        - 9-10 poin: Menunjukkan critical thinking yang excellent dengan contoh konkret
        - 7-8 poin: Menunjukkan kemampuan analitis yang baik
        - 5-6 poin: Menunjukkan pemahaman dasar tentang analisis
        - 3-4 poin: Kemampuan analitis kurang terlihat
        - 0-2 poin: Tidak menunjukkan kemampuan berpikir kritis

        Skor: __/10
        Justifikasi: [Tuliskan analisis Anda]
        Evidence: [Quote atau contoh yang menunjukkan kemampuan analitis]

        **TOTAL KATEGORI 5: __/10**

        ---

        ## RINGKASAN PENILAIAN

        **TOTAL SKOR: __/100**

        ### Breakdown Skor:
        - Kategori 1 (Kualitas Penyampaian): __/25
        - Kategori 2 (Latar Belakang): __/20
        - Kategori 3 (Pengalaman Review): __/25
        - Kategori 4 (Motivasi & Komitmen): __/20
        - Kategori 5 (Kemampuan Analitis): __/10

        ### Rekomendasi Akhir:
        [ ] **SANGAT DIREKOMENDASIKAN** (85-100 poin)
        [ ] **DIREKOMENDASIKAN** (70-84 poin)
        [ ] **DIPERTIMBANGKAN** (55-69 poin)
        [ ] **TIDAK DIREKOMENDASIKAN** (<55 poin)

        ### Kekuatan Utama Kandidat:
        1. [Tuliskan 2-3 kekuatan utama]
        2. 
        3. 

        ### Area yang Perlu Diperhatikan:
        1. [Tuliskan 2-3 area concern jika ada]
        2. 
        3. 

        ### Kesimpulan & Rekomendasi:
        [Tuliskan ringkasan objektif 3-5 kalimat tentang kandidat ini, apakah cocok untuk posisi reviewer, dan rekomendasi next steps]

        ---

        ## CATATAN PENTING DALAM PENILAIAN:

        1. **Objektifitas**: Hindari bias terhadap aksen, gaya komunikasi, atau latar belakang kandidat
        2. **Evidence-based**: Setiap skor harus didukung dengan evidence konkret dari video
        3. **Konsistensi**: Gunakan standar yang sama untuk semua kandidat
        4. **Fairness**: Pertimbangkan bahwa nervousness dalam video adalah hal normal
        5. **Context**: Jika ada informasi tambahan yang relevan, sebutkan dalam justifikasi

        ---

        Selesaikan penilaian Anda dengan format di atas. Pastikan setiap skor disertai justifikasi yang jelas dan evidence spesifik.
        """
    
    return prompt