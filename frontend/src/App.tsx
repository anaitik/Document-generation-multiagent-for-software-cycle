import React, { useState } from 'react';
import { api, type ProjectState } from './api';

interface Section {
  heading: string;
  content: string;
}

interface DraftData {
  title: string;
  sections: Section[];
}

interface Milestone {
  name: string;
  deadline_estimate: string;
  description?: string;
}

interface FinalPlan {
  milestones: Milestone[];
  immediate_tasks?: string[];
}

export default function App() {
  const [idea, setIdea] = useState('');
  const [projectId, setProjectId] = useState<string | null>(null);
  const [state, setState] = useState<ProjectState | null>(null);
  const [loading, setLoading] = useState(false);

  const startProject = async () => {
    setLoading(true);
    try {
      const res = await api.startProject(idea);
      setProjectId(res.data.project_id);
      setState(res.data.state);
    } catch {
      alert('Error starting project');
    }
    setLoading(false);
  };

  const nextStep = async () => {
    if (!projectId) return;
    setLoading(true);
    try {
      const res = await api.nextStep(projectId);
      setState(res.data.state);
    } catch {
      alert('Error executing step');
    }
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gray-900 text-white p-8">
      <h1 className="text-3xl font-bold mb-6 text-blue-400">Nova Docs Architect</h1>

      {!projectId ? (
        <div className="bg-gray-800 p-6 rounded-lg shadow-lg">
          <h2 className="text-xl mb-4">Start New Project</h2>
          <textarea
            className="w-full p-3 bg-gray-700 rounded text-white mb-4"
            rows={4}
            placeholder="Describe your project idea (e.g., Build a weather app)..."
            value={idea}
            onChange={(e) => setIdea(e.target.value)}
          />
          <button
            onClick={startProject}
            disabled={loading || !idea}
            className="bg-blue-600 hover:bg-blue-500 px-6 py-2 rounded font-bold disabled:opacity-50"
          >
            {loading ? 'Initializing...' : 'Start Project'}
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Control Panel */}
          <div className="bg-gray-800 p-6 rounded-lg">
            <h2 className="text-xl mb-4">Execution Control</h2>
            <div className="mb-4">
              <span className="text-gray-400">Current Step:</span>
              <span className="ml-2 font-mono text-yellow-400">{state?.step}</span>
            </div>

            {state?.step !== 'completed' && state?.step !== 'error' && (
              <button
                onClick={nextStep}
                disabled={loading}
                className="bg-green-600 hover:bg-green-500 px-6 py-2 rounded font-bold w-full"
              >
                {loading ? 'Agent Working...' : 'Execute Next Step'}
              </button>
            )}

            <div className="mt-6">
              <h3 className="text-sm font-bold text-gray-400 mb-2">System Logs</h3>
              <div className="bg-black p-3 rounded h-48 overflow-y-auto font-mono text-xs">
                {state?.logs.map((log, i) => (
                  <div
                    key={i}
                    className={`mb-1 ${log.level === 'error' ? 'text-red-400' : 'text-green-400'}`}
                  >
                    {log.message}
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Output Panel */}
          <div className="bg-gray-800 p-6 rounded-lg overflow-y-auto max-h-[80vh]">
            <h2 className="text-xl mb-4">Live Output</h2>

            {state?.research_data && (
              <div className="mb-4 border-l-4 border-blue-500 pl-4">
                <h3 className="font-bold text-blue-400">1. Research Data</h3>
                <pre className="text-xs bg-gray-900 p-2 rounded mt-2 overflow-x-auto">
                  {JSON.stringify(state.research_data, null, 2)}
                </pre>
              </div>
            )}

            {state?.draft_data && (
              <div className="mb-4 border-l-4 border-purple-500 pl-4">
                <h3 className="font-bold text-purple-400">2. Draft Document</h3>
                <div className="bg-gray-900 p-3 rounded mt-2">
                  <h4 className="font-bold">{(state.draft_data as DraftData).title}</h4>
                  {(state.draft_data as DraftData).sections?.map((s, i) => (
                    <div key={i} className="mt-2">
                      <h5 className="font-semibold text-sm text-gray-300">{s.heading}</h5>
                      <p className="text-sm text-gray-400">{s.content}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {state?.final_plan && (
              <div className="mb-4 border-l-4 border-green-500 pl-4">
                <h3 className="font-bold text-green-400">3. Project Plan</h3>
                <ul className="list-disc list-inside text-sm mt-2">
                  {(state.final_plan as FinalPlan).milestones?.map((m, i) => (
                    <li key={i}>
                      {m.name} ({m.deadline_estimate})
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
