export interface College {
  id: number;
  name: string;
  state?: string;
  city?: string;
  courses?: string[];
  ranking?: string;
  fees?: string;
}

export interface Scholarship {
  id: number;
  title: string;
  provider?: string;
  eligibility?: string;
  deadline?: string;
}

export interface Exam {
  id: number;
  name: string;
  date?: string;
  syllabus?: string;
}

export interface Admission {
  id: number;
  college_id: number;
  application_status: string;
  deadline?: string;
}

export interface NotificationItem {
  id: number;
  title: string;
  message: string;
  channel: string;
  read: boolean;
}

export interface Recommendation {
  id: number;
  payload: { query?: string; answer?: string };
  confidence?: string;
}
