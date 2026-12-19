export type DomainType = 'data' | 'software' | 'ai';

export interface ProjectMetric {
  label: string;
  value: string;
}

export interface ProjectItem {
  id: string;
  title: string;
  domain: DomainType;
  category: 'work' | 'research';
  year: string;
  summary: string;
  rowMetric?: string;
  caseStudyUrl?: string;
  metrics: ProjectMetric[];
  technologies: string[];
  githubUrl?: string;
  liveUrl?: string;
}

export interface SkillItem {
  name: string;
  context: string;
}

export interface CompetencyGroup {
  id: string;
  title: string;
  pillar: DomainType;
  description: string;
  skills: SkillItem[];
}
