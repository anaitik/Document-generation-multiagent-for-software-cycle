import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000';

export interface ProjectState {
  step: string;
  project_idea: string;
  research_data?: unknown;
  draft_data?: unknown;
  review_data?: unknown;
  final_plan?: unknown;
  logs: { level: string; message: string }[];
}

export interface StartProjectResponse {
  project_id: string;
  state: ProjectState;
}

export interface NextStepResponse {
  state: ProjectState;
}

export const api = {
  startProject: (idea: string, attachments: string[] = []) =>
    axios.post<StartProjectResponse>(`${API_URL}/api/projects/start`, {
      idea,
      attachments,
    }),

  nextStep: (projectId: string) =>
    axios.post<NextStepResponse>(`${API_URL}/api/projects/${projectId}/next`),

  getState: (projectId: string) =>
    axios.get<{ state: ProjectState }>(`${API_URL}/api/projects/${projectId}`),
};
