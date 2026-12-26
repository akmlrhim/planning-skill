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

### 5. Architecture

The checker reads the supplied Markdown files, resolves each local link relative to its source file, and checks the target on disk. It needs no network access.

```mermaid
flowchart LR
    Author -->|Markdown paths| Checker[Link checker]
    Checker -->|Read sources and check targets| Disk[Local filesystem]
    Disk -->|File contents and path status| Checker
    Checker -->|Missing links and exit code| Terminal
```

### 6. Database Schema

Each check uses the current files on disk. The checker holds the source path and target in memory only for the current run. It prints missing links and discards the results on exit, so it needs no database.

```mermaid
flowchart LR
    Link[Source path and relative link] --> Path[Resolved target path]
    Path -->|Missing| Report[Print source and missing target]
    Path -->|Exists| Done[Discard temporary values]
    Report --> Done
```

### 7. Tech Stack

A command-line runtime with local file access is required. The implementation language remains open.

#### Implementation Principles

- Resolve relative links against the source file's directory, even when the author runs the checker from another directory.
- Check targets locally. Leave the source files unchanged and write no results to disk.
