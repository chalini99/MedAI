import { Link } from "react-router-dom";

export default function Landing() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-white to-gray-50 text-gray-900">

      {/* NAVBAR */}
      <nav className="flex justify-between items-center px-10 py-6">
        <div className="flex items-center space-x-2">
          <div className="bg-blue-600 text-white p-2 rounded-lg font-bold">♥</div>
          <span className="text-xl font-bold">HealthInsight</span>
        </div>

        <Link
          to="/dashboard"
          className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-2 rounded-lg shadow-md transition"
        >
          Get Started
        </Link>
      </nav>

      {/* HERO SECTION */}
      <section className="max-w-7xl mx-auto px-10 py-16 grid md:grid-cols-2 gap-12 items-center">

        {/* LEFT */}
        <div>
          <span className="bg-blue-100 text-blue-600 px-4 py-1 rounded-full text-sm">
            AI-Powered Medical Analysis
          </span>

          <h1 className="text-5xl font-extrabold mt-6 leading-tight">
            Understand Your <br />
            Medical Reports <br />
            <span className="text-blue-600">in Seconds</span>
          </h1>

          <p className="text-gray-600 mt-6 text-lg">
            Upload any lab report and get instant AI-powered analysis,
            risk detection, simplified explanations, and personalized
            health recommendations.
          </p>

          <div className="mt-8 flex items-center space-x-6">
            <Link
              to="/upload"
              className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-3 rounded-xl shadow-lg transition"
            >
              Upload Report →
            </Link>

            <a
              href="#how"
              className="text-gray-700 font-medium hover:text-blue-600 transition"
            >
              See How It Works
            </a>
          </div>

          <p className="text-sm text-gray-500 mt-6">
            10,000+ reports analyzed
          </p>
        </div>

        {/* RIGHT MOCK CARD */}
        <div className="bg-white shadow-2xl rounded-2xl p-6 border">

          <div className="flex justify-between items-center">
            <h2 className="font-bold text-blue-600">
              HEALTHINSIGHT REPORT
            </h2>
            <span className="bg-yellow-100 text-yellow-700 px-3 py-1 text-sm rounded-full">
              Moderate Risk
            </span>
          </div>

          <div className="bg-gray-100 p-4 rounded-lg mt-4 text-sm text-gray-700">
            <strong>AI Summary:</strong> Your cholesterol is elevated and WBC
            is slightly above normal. Consider dietary adjustments and
            follow-up in 3 months.
          </div>

          <div className="mt-6 space-y-3 text-sm">

            <div className="flex justify-between bg-green-50 p-3 rounded-lg">
              <span>Hemoglobin</span>
              <span className="text-green-600 font-medium">Normal</span>
            </div>

            <div className="flex justify-between bg-yellow-50 p-3 rounded-lg">
              <span>WBC Count</span>
              <span className="text-yellow-600 font-medium">High</span>
            </div>

            <div className="flex justify-between bg-green-50 p-3 rounded-lg">
              <span>Glucose</span>
              <span className="text-green-600 font-medium">Normal</span>
            </div>

            <div className="flex justify-between bg-yellow-50 p-3 rounded-lg">
              <span>Cholesterol</span>
              <span className="text-yellow-600 font-medium">High</span>
            </div>

          </div>

          <div className="bg-blue-50 p-4 rounded-lg mt-6 text-sm">
            <strong>Recommendation:</strong> Reduce saturated fat intake and
            increase fiber. Schedule a lipid panel retest in 90 days.
          </div>

        </div>
      </section>

      {/* FEATURES */}
      <section className="bg-gray-50 py-20 text-center">
        <h2 className="text-3xl font-bold">
          Everything you need to understand your health data
        </h2>

        <div className="max-w-6xl mx-auto grid md:grid-cols-3 gap-10 mt-12 px-10">

          <div className="bg-white p-8 rounded-2xl shadow-md">
            <h3 className="font-bold text-xl mb-4">
              AI Report Analysis
            </h3>
            <p className="text-gray-600">
              Advanced OCR + NLP extracts and analyzes lab results instantly.
            </p>
          </div>

          <div className="bg-white p-8 rounded-2xl shadow-md">
            <h3 className="font-bold text-xl mb-4">
              Risk Detection
            </h3>
            <p className="text-gray-600">
              Automatically classifies results into Low, Moderate, or High risk.
            </p>
          </div>

          <div className="bg-white p-8 rounded-2xl shadow-md">
            <h3 className="font-bold text-xl mb-4">
              Simple Explanations
            </h3>
            <p className="text-gray-600">
              Converts complex medical terms into easy-to-understand language.
            </p>
          </div>

        </div>
      </section>

      {/* HOW IT WORKS */}
      <section id="how" className="py-20 text-center">
        <h2 className="text-3xl font-bold">
          Three simple steps to clarity
        </h2>

        <div className="max-w-6xl mx-auto grid md:grid-cols-3 gap-10 mt-12 px-10">

          <div>
            <h3 className="font-bold text-lg">1. Upload Report</h3>
            <p className="text-gray-600 mt-3">
              Upload PDF, image, or scan. Our system handles the rest.
            </p>
          </div>

          <div>
            <h3 className="font-bold text-lg">2. AI Analyzes Data</h3>
            <p className="text-gray-600 mt-3">
              AI extracts values, cross-references ranges, and flags anomalies.
            </p>
          </div>

          <div>
            <h3 className="font-bold text-lg">3. Get Clear Insights</h3>
            <p className="text-gray-600 mt-3">
              Receive risk levels, explanations, and next-step recommendations.
            </p>
          </div>

        </div>
      </section>

      {/* CTA */}
      <section className="bg-blue-600 text-white py-20 text-center rounded-t-3xl">
        <h2 className="text-4xl font-bold">
          Take Control of Your Health Today
        </h2>

        <p className="mt-6 text-lg opacity-90">
          Join thousands gaining clarity on their medical reports.
        </p>

        <Link
          to="/dashboard"
          className="inline-block mt-8 bg-white text-blue-600 px-8 py-3 rounded-xl font-semibold shadow-lg hover:bg-gray-100 transition"
        >
          Analyze My Report Now →
        </Link>
      </section>

      {/* FOOTER */}
      <footer className="text-center py-6 text-gray-500 text-sm">
        © 2026 HealthInsight AI — Secure • Private • AI Powered
      </footer>

    </div>
  );
}
