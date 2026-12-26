# Worked examples

The [Fuspek sales dashboard](../skills/prd-planning/references/fuspek-prd.md) shows all seven sections in Indonesian, including the sales calculations, CSV export sequence, and database relationships. The shorter examples below show how a different brief changes the plan.

## A school loan desk

> @prd-planning Buatkan website peminjaman alat sekolah. Guru boleh meminjam alat yang tersedia. Hanya petugas yang boleh mencatat pengembalian dan kondisi alat. Alat yang sedang dipinjam tidak bisa dipinjam lagi.

The agent writes only `PRD.md` in the project root and stops. The website request becomes requirements and acceptance checks like these:

- **FR-01:** Guru dapat meminjam alat yang belum memiliki pinjaman aktif.
- **FR-02:** Hanya petugas yang dapat mencatat pengembalian dan kondisi alat.

### 3.1 Pinjam alat (FR-01)

Guru memilih alat, lalu mengonfirmasi peminjaman. Saat menerima konfirmasi, sistem memeriksa kembali apakah ada pinjaman aktif untuk alat tersebut.

**Kriteria penerimaan.** Dua guru membuka daftar saat satu proyektor masih tersedia. Guru pertama berhasil meminjamnya. Ketika guru kedua mengonfirmasi, sistem memberi tahu bahwa proyektor sudah dipinjam. Hanya ada satu pinjaman aktif untuk proyektor itu.

### A. Pinjam proyektor (3.1)

1. Guru memilih proyektor yang tersedia.
2. Guru mengonfirmasi peminjaman.
3. Jika proyektor masih tersedia, guru melihat catatan pinjaman. Jika sudah dipinjam, guru dapat memilih alat lain.

The data model must support checking for an active loan by equipment ID. The brief leaves the choice of database open.

## An offline link checker

> Draft a PRD for a tool that reads Markdown files and reports missing local links. It must work offline, write nothing, and exit with code 1 for broken links or 0 for a clean run.

**Acceptance check.** Given `guide/start.md` links to `../map.md` and the target is missing, the tool reports the source and target, exits with code `1`, and leaves the files unchanged. After the author creates `map.md`, the same check exits with code `0` if all other links resolve.

**Architecture.** The tool reads the supplied files, resolves each relative path from the containing file's directory, and prints missing targets. It needs no network access.

**Database Schema.** The tool reads files for one run and discards the results on exit. There is no persistent database.

**Tech Stack.** A command-line runtime with local file access is required. The implementation language remains open.
