const BASE_URL = "http://127.0.0.1:8000";

export const uploadReport = async (file: File) => {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${BASE_URL}/upload`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    throw new Error("Upload failed");
  }

  return response.json();
};

export const fetchReports = async () => {
  const response = await fetch(`${BASE_URL}/reports`);
  
  if (!response.ok) {
    throw new Error("Failed to fetch reports");
  }
  
  return response.json();
};

export const getReports = async () => {
  return fetchReports();
};

export const getDashboardStats = async () => {
  const reports = await fetchReports();
  
  if (!reports || reports.length === 0) {
    return {
      total_reports: 0,
      total_tests: 0,
      critical_alerts: 0,
      latest_date: null,
      recent_reports: [],
      alerts: []
    };
  }
  
  const total_reports = reports.length;
  const total_tests = reports.reduce((sum: number, r: any) => sum + (r.parameters?.length || 0), 0);
  const critical_alerts = reports.filter((r: any) => r.risk_level === "High").length;
  const latest_date = reports[reports.length - 1]?.upload_date;
  const recent_reports = reports.slice(-5).reverse();
  
  const alerts = reports
    .filter((r: any) => r.risk_level === "High")
    .flatMap((r: any) => 
      r.parameters
        ?.filter((p: any) => p.is_abnormal)
        .map((p: any) => ({
          message: `${p.name} is abnormal: ${p.value} ${p.unit}`,
          severity: "critical",
          reportId: r.id
        })) || []
    )
    .slice(0, 5);
  
  return {
    total_reports,
    total_tests,
    critical_alerts,
    latest_date,
    recent_reports,
    alerts
  };
};

export const getTrends = async () => {
  const reports = await fetchReports();
  
  if (!reports || reports.length === 0) {
    return {
      glucose: [],
      cholesterol: [],
      hemoglobin: [],
      risk_distribution: { Low: 0, Moderate: 0, High: 0 }
    };
  }
  
  return {
    glucose: reports.map((r: any) => ({
      date: r.upload_date?.split('T')[0] || '',
      value: parseFloat(r.parameters?.find((p: any) => p.name === "Glucose")?.value || 0)
    })).filter((t: any) => t.value > 0),
    cholesterol: reports.map((r: any) => ({
      date: r.upload_date?.split('T')[0] || '',
      value: parseFloat(r.parameters?.find((p: any) => p.name === "Cholesterol")?.value || 0)
    })).filter((t: any) => t.value > 0),
    hemoglobin: reports.map((r: any) => ({
      date: r.upload_date?.split('T')[0] || '',
      value: parseFloat(r.parameters?.find((p: any) => p.name === "Hemoglobin")?.value || 0)
    })).filter((t: any) => t.value > 0),
    risk_distribution: {
      Low: reports.filter((r: any) => r.risk_level === "Low").length,
      Moderate: reports.filter((r: any) => r.risk_level === "Moderate").length,
      High: reports.filter((r: any) => r.risk_level === "High").length
    }
  };
};
