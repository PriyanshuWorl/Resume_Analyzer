import { useState } from "react";

import Header from "../components/Header";
import UploadSection from "../components/UploadSection";
import JobDescriptionInput from "../components/JobDescriptionInput";
import AnalyzeButton from "../components/AnalyzeButton";
import MatchCard from "../components/MatchCard";
import SkillsCard from "../components/SkillCard";
import Loading from "../components/Loading";
import VerdictCard from "../components/VerdictCard";

import { analyzeResume } from "../services/api";

export default function Home() {
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);

  async function handleAnalyze() {
    if (!resume || !jobDescription.trim()) {
      alert("Please upload a resume and enter a job description.");
      return;
    }

    try {
      setLoading(true);

      const result = await analyzeResume(resume, jobDescription);

      setAnalysis(result);
    } catch (err) {
      console.error(err);
      alert("Something went wrong.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-slate-100">

      <Header />

      <div className="max-w-7xl mx-auto px-8 py-10">

        <div className="grid lg:grid-cols-2 gap-8">

          <UploadSection
            file={resume}
            onFileChange={setResume}
          />

          <JobDescriptionInput
            value={jobDescription}
            onChange={setJobDescription}
          />

        </div>

        <div className="mt-8">

          <AnalyzeButton
            loading={loading}
            onClick={handleAnalyze}
          />

        </div>

        {loading && <Loading />}

        {analysis && !loading && (

          <div className="mt-12 space-y-8">

            <MatchCard
              percentage={analysis.percentage_match}
            />

            <div className="grid md:grid-cols-2 gap-8">

              <SkillsCard
                title="Matching Skills"
                skills={analysis.matching_skills}
                color="bg-green-500"
              />

              <SkillsCard
                title="Missing Skills"
                skills={analysis.missing_skills}
                color="bg-red-500"
              />

            </div>

            <VerdictCard
            verdict={analysis.verdict}
            reasons={analysis.reasons}
            />

          </div>

        )}

      </div>

    </div>
  );
}