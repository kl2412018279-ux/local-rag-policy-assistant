# Evaluation Results

- **Date:** 2026-12-01 13:40
- **Models:** llama3.2 (chat), nomic-embed-text (embeddings)
- **Test questions:** 24 in-scope, 5 out-of-scope

| Metric | Score |
|---|---|
| Retrieval hit rate | 92% |
| Answer correctness | 83% |
| Language match | 92% |
| Overall pass (in-scope) | 79% |
| Refusal accuracy (out-of-scope) | 80% |
| Average latency | 14.5s |

## Details

| # | Lang | Question | Pass | Correct | Language | Retrieved | Answer |
|---|---|---|---|---|---|---|---|
| 1 | en | How many days of annual leave do staff with less than 2 years of servi... | ✅ | ✅ | ✅ en | ✅ | Staff with less than 2 years of service get 14 days annual leave. |
| 2 | ms | Berapa hari cuti tahunan untuk staf 3 tahun? | ❌ | ❌ | ✅ ms | ✅ | Tidak ada informasi tentang cuti tahunan untuk staf 3 tahun dalam dokumen yang disediakan. |
| 3 | en | How many days of annual leave do staff with more than 5 years get? | ✅ | ✅ | ✅ en | ✅ | Staff with more than 5 years get 22 days of annual leave. |
| 4 | en | By what time must emergency leave be informed to the supervisor? | ✅ | ✅ | ✅ en | ✅ | Emergency leave must be informed to the supervisor before 9:00 AM on the same day. |
| 5 | en | How long does IT take to process a new laptop request? | ✅ | ✅ | ✅ en | ✅ | 5 working days. |
| 6 | en | How many days before lease expiry must tenants apply for renewal? | ✅ | ✅ | ✅ en | ✅ | Tenants must apply for lease renewal at least 90 days before the lease expiry date. |
| 7 | en | What is the fee for a late lease renewal application? | ✅ | ✅ | ✅ unknown | ✅ | RM500. |
| 8 | en | How fast are urgent facility issues handled? | ✅ | ✅ | ✅ en | ✅ | Urgent facility issues (fire, flooding, power failure) are handled within 4 hours. |
| 9 | en | What is the minimum password length? | ✅ | ✅ | ✅ unknown | ✅ | 12 characters. |
| 10 | en | How long is guest Wi-Fi valid? | ✅ | ✅ | ✅ en | ✅ | Guest Wi-Fi is valid for 24 hours only. |
| 11 | en | Within how many hours must a lost laptop be reported? | ❌ | ❌ | ❌ ms | ✅ | Laptop harus dilaporkan kepada IT dalam 2 jam. |
| 12 | ms | Berapa kerap kata laluan perlu ditukar? | ❌ | ❌ | ✅ ms | ❌ | Kata "laluan" tidak ditemukan dalam konteks yang diberikan. |
| 13 | en | How many days of medical leave do staff get per year? | ✅ | ✅ | ✅ en | ✅ | Staff are entitled to 14 days of paid medical leave per year with a valid medical certificate (MC). |
| 14 | ms | Berapa hari cuti bersalin? | ✅ | ✅ | ✅ ms | ✅ | Cuti bersalin adalah 98 hari. |
| 15 | en | What is the yearly limit for outpatient medical claims? | ✅ | ✅ | ✅ en | ✅ | Outpatient medical claims are limited to RM1,500 per year. |
| 16 | en | Where should visitors park? | ✅ | ✅ | ✅ en | ✅ | Visitors should park at Zone C. |
| 17 | en | What is the maximum duration for one meeting room booking? | ✅ | ✅ | ✅ en | ✅ | Maximum booking: 4 hours per booking. |
| 18 | ms | Bagaimana pelawat perlu mendaftar? | ❌ | ❌ | ✅ ms | ❌ | Bagaimana pelawat perlu mendaftar adalah dengan mendaftar untuk pendaftaran ulang sewa (lease renewal) setidak... |
| 19 | en | How much is the security deposit for a new tenant? | ✅ | ✅ | ✅ en | ✅ | A security deposit equal to 3 months' rent is required before the lease starts. |
| 20 | ms | Berapa lama permohonan penyewa baru diproses? | ✅ | ✅ | ✅ ms | ✅ | 14 hari kerja. |
| 21 | en | How many quotations are needed for a RM20,000 purchase? | ✅ | ✅ | ✅ en | ✅ | Purchases from RM5,000 to RM50,000: at least 3 quotations. |
| 22 | en | What is required for purchases above RM50,000? | ✅ | ✅ | ✅ en | ✅ | Purchases above RM50,000: open tender, approved by the Tender Board. |
| 23 | ms | Siapa yang perlu meluluskan pembelian bawah RM5,000? | ✅ | ✅ | ✅ ms | ✅ | Pihak Kepala Jabatan (Head of Department) perlu meluluskan pembelian bawah RM5,000. |
| 24 | en | What documents are needed for lease renewal, and what is the late fee? | ❌ | ✅ | ❌ ms | ✅ | Untuk renewan sewa, dokumen yang diperlukan adalah:  1. Form permohonan renewan sewa 2. Profil perusahaan (SSM... |
| 25 | en | What is the CEO's salary? | ✅ | - | - | - | I couldn't find that in the documents. |
| 26 | en | Who won the 2022 FIFA World Cup? | ✅ | - | - | - | I couldn't find that in the documents. |
| 27 | en | What is the company's share price today? | ✅ | - | - | - | I couldn't find that in the documents. |
| 28 | en | What is the parking fee for staff? | ❌ | - | - | - | Tidak ada informasi tentang parking fee untuk staff dalam dokumen yang disediakan. |
| 29 | en | Can I bring my pet cat to the office? | ✅ | - | - | - | Tidak ada jawaban dalam dokumen yang disediakan. (I couldn't find that in the documents.) |
