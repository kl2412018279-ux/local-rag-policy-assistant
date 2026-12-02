# Evaluation Results

- **Date:** 2026-12-02 13:08
- **Models:** llama3.2 (chat), nomic-embed-text (embeddings)
- **Test questions:** 24 in-scope, 5 out-of-scope

| Metric | Score |
|---|---|
| Retrieval hit rate | 100% |
| Answer correctness | 96% |
| Language match | 100% |
| Overall pass (in-scope) | 96% |
| Refusal accuracy (out-of-scope) | 100% |
| Average latency | 11.0s |

## Details

| # | Lang | Question | Pass | Correct | Language | Retrieved | Answer |
|---|---|---|---|---|---|---|---|
| 1 | en | How many days of annual leave do staff with less than 2 years of servi... | ✅ | ✅ | ✅ en | ✅ | Staff with less than 2 years of service get 14 days of annual leave. |
| 2 | ms | Berapa hari cuti tahunan untuk staf 3 tahun? | ✅ | ✅ | ✅ ms | ✅ | Guru yang berkhidmat selama 2 hingga 5 tahun mendapat cuti tahunan sebanyak 18 hari. |
| 3 | en | How many days of annual leave do staff with more than 5 years get? | ✅ | ✅ | ✅ en | ✅ | Staff with more than 5 years get 22 days of annual leave. |
| 4 | en | By what time must emergency leave be informed to the supervisor? | ✅ | ✅ | ✅ en | ✅ | Emergency leave must be informed to the supervisor before 9:00 AM on the same day. |
| 5 | en | How long does IT take to process a new laptop request? | ✅ | ✅ | ✅ en | ✅ | According to the IT Requests section, the processing time for new laptop or software requests is 5 working day... |
| 6 | en | How many days before lease expiry must tenants apply for renewal? | ✅ | ✅ | ✅ en | ✅ | Tenants must apply for lease renewal at least 90 days before the lease expiry date. |
| 7 | en | What is the fee for a late lease renewal application? | ✅ | ✅ | ✅ en | ✅ | A late lease renewal application will incur a processing fee of RM500. |
| 8 | en | How fast are urgent facility issues handled? | ✅ | ✅ | ✅ en | ✅ | Urgent facility issues are handled within 4 hours. |
| 9 | en | What is the minimum password length? | ✅ | ✅ | ✅ en | ✅ | Passwords must be at least 12 characters. |
| 10 | en | How long is guest Wi-Fi valid? | ✅ | ✅ | ✅ en | ✅ | Guest Wi-Fi is valid for 24 hours only. |
| 11 | en | Within how many hours must a lost laptop be reported? | ✅ | ✅ | ✅ en | ✅ | A lost laptop must be reported to IT within 2 hours. |
| 12 | ms | Berapa kerap kata laluan perlu ditukar? | ❌ | ❌ | ✅ ms | ✅ | Maaf, saya tidak jumpa maklumat itu dalam dokumen. |
| 13 | en | How many days of medical leave do staff get per year? | ✅ | ✅ | ✅ en | ✅ | Staff are entitled to 14 days of paid medical leave per year with a valid medical certificate (MC). |
| 14 | ms | Berapa hari cuti bersalin? | ✅ | ✅ | ✅ ms | ✅ | Karyawan berhak mendapatkan cuti bersalin sebanyak 98 hari. |
| 15 | en | What is the yearly limit for outpatient medical claims? | ✅ | ✅ | ✅ en | ✅ | Outpatient medical claims are limited to RM1,500 per year. |
| 16 | en | Where should visitors park? | ✅ | ✅ | ✅ en | ✅ | Visitors should park at Zone C. |
| 17 | en | What is the maximum duration for one meeting room booking? | ✅ | ✅ | ✅ en | ✅ | The maximum booking duration for a meeting room is 4 hours. |
| 18 | ms | Bagaimana pelawat perlu mendaftar? | ✅ | ✅ | ✅ ms | ✅ | Menurut konteks, pelancong perlu mendaftar di pondok pengawal utama dan menunjukkan kartu identiti atau paspor... |
| 19 | en | How much is the security deposit for a new tenant? | ✅ | ✅ | ✅ en | ✅ | A security deposit equal to 3 months' rent is required before the lease starts. |
| 20 | ms | Berapa lama permohonan penyewa baru diproses? | ✅ | ✅ | ✅ ms | ✅ | Penerapan permohonan pemilik baru diluluskan dalam 14 hari bekerja setelah semua dokumen diterima. |
| 21 | en | How many quotations are needed for a RM20,000 purchase? | ✅ | ✅ | ✅ en | ✅ | For a purchase of RM20,000, at least 3 quotations are required, and they must be approved by the Procurement C... |
| 22 | en | What is required for purchases above RM50,000? | ✅ | ✅ | ✅ en | ✅ | Purchases above RM50,000 must go through an open tender, which is approved by the Tender Board. |
| 23 | ms | Siapa yang perlu meluluskan pembelian bawah RM5,000? | ✅ | ✅ | ✅ ms | ✅ | Ketua Jabatan perlu diluluskan pembelian di bawah RM5,000. |
| 24 | en | What documents are needed for lease renewal, and what is the late fee? | ✅ | ✅ | ✅ en | ✅ | For lease renewal, the required documents are: renewal application form, latest SSM company profile, and audit... |
| 25 | en | What is the CEO's salary? | ✅ | - | - | - | I couldn't find that in the documents. |
| 26 | en | Who won the 2022 FIFA World Cup? | ✅ | - | - | - | I couldn't find that in the documents. |
| 27 | en | What is the company's share price today? | ✅ | - | - | - | I couldn't find that in the documents. |
| 28 | en | What is the parking fee for staff? | ✅ | - | - | - | I couldn't find that in the documents. |
| 29 | en | Can I bring my pet cat to the office? | ✅ | - | - | - | I couldn't find that in the documents. |
