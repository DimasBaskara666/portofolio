export interface CredentialItem {
  title: string;
  detail: string;
  url?: string;
}

export interface PublicationItem {
  title: string;
  venue: string;
  role: string;
  date: string;
  summary: string;
  url?: string;
  linkLabel?: string;
  featured?: boolean;
}

export interface ProfileData {
  name: string;
  role: string;
  location: string;
  timezone: string;
  githubUrl: string;
  linkedinUrl: string;
  email: string;
  cvUrl: string;
  credentials: CredentialItem[];
  publications: PublicationItem[];
}

export const profile: ProfileData = {
  name: 'Dimas Bratakusumah',
  role: 'Junior Data Engineer · Bandung, Indonesia (UTC+7)',
  location: 'Bandung',
  timezone: 'UTC+7',
  githubUrl: 'https://github.com/DimasBaskara666',
  linkedinUrl: 'https://www.linkedin.com/in/dimas-bratakusumah/',
  email: 'dimasbratakusumah@gmail.com',
  cvUrl: '/cv.pdf',
  credentials: [
    {
      title: 'Best Paper Award',
      detail: 'IEEE IC3INA 2026, first author',
      url: 'https://doi.org/10.1109/IC3INA72033.2026.11714643',
    },
    {
      title: 'Scopus Q1 journal paper',
      detail: 'Library Hi Tech, co-author',
      url: 'https://doi.org/10.1108/LHT-08-2025-0202',
    },
    {
      title: 'Registered software copyright',
      detail: 'HKI EC002025156074, DJKI',
    },
    {
      title: 'S.Kom, cum laude',
      detail: 'Informatics, ITENAS, GPA 3.66',
    },
  ],
  publications: [
    {
      title: 'A Comparative Evaluation of Topic Modeling Methods for Researcher-to-Research-Group Recommendation',
      venue: '13th International Conference on Computer, Control, Informatics and its Applications (IEEE IC3INA 2026)',
      role: 'First author · Best Paper Award',
      date: 'Sep 2026',
      summary: 'Controlled benchmark of BERTopic, LDA, and NMF across 11,111 publications from 3,257 researchers (NDCG@5: 0.736, MRR: 0.809).',
      url: 'https://doi.org/10.1109/IC3INA72033.2026.11714643',
      linkLabel: 'DOI 10.1109/IC3INA72033.2026.11714643',
      featured: true,
    },
    {
      title: 'Collab identifier: a prototype for uncovering research collaboration themes using BERTopic',
      venue: 'Library Hi Tech (Emerald Publishing), Vol. 44 No. 6, pp. 781-800',
      role: 'Co-author · Scopus Q1 journal',
      date: 'Oct 2026',
      summary: 'Scopus metadata ingestion pipeline and thematic clustering prototype built during research internship at BRIN PRSDI.',
      url: 'https://doi.org/10.1108/LHT-08-2025-0202',
      linkLabel: 'DOI 10.1108/LHT-08-2025-0202',
      featured: true,
    },
    {
      title: 'Collab Identifier (Software Registration)',
      venue: 'Directorate General of Intellectual Property (DJKI Kemenkumham RI)',
      role: 'Registered Software Copyright (HKI)',
      date: 'Jun 2025',
      summary: 'Desktop Python and PyQt6 application registered under No. EC002025156074.',
      featured: true,
    },
    {
      title: 'Implementation of a QR Code-Based Attendance System to Support Student Attendance Management at SMA Negeri 2 Cimalaka',
      venue: 'Jurnal Ilmu Pendidikan dan Sains Islam Interdisipliner (JIPSI), Vol. 5 No. 4',
      role: 'Co-author · Applied systems paper',
      date: 'Oct 2026',
      summary: 'Field deployment of a QR code attendance tracking system for secondary school operations.',
      url: 'https://journal.amorfati.id/index.php/JIPSI/article/view/1807',
      linkLabel: 'JIPSI Article 1807',
      featured: false,
    },
  ],
};
