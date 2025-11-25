import React, { useState, Component } from 'react';

// ==========================================
// 1. 错误边界组件 (Error Boundary)
// 核心修复：防止应用因单一组件错误而导致整个页面白屏
// ==========================================
class ErrorBoundary extends Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false, error: null };
  }

  static getDerivedStateFromError(error) {
    return { hasError: true, error };
  }

  componentDidCatch(error, errorInfo) {
    console.error("App Crashed:", error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      return (
        <div className="min-h-screen flex flex-col items-center justify-center bg-slate-50 p-6 text-center">
          <div className="bg-white p-8 rounded-2xl shadow-xl max-w-md border border-red-100">
            <div className="w-16 h-16 bg-red-50 rounded-full flex items-center justify-center mx-auto mb-4 text-red-500">
              <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
            </div>
            <h2 className="text-xl font-bold text-slate-800 mb-2">应用遇到了一点小问题</h2>
            <p className="text-slate-500 text-sm mb-6">这种错误通常发生在页面重新加载时。点击下方按钮重置应用即可恢复。</p>
            <button 
              onClick={() => {
                this.setState({ hasError: false });
                window.location.reload();
              }}
              className="w-full py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl font-bold transition-colors shadow-md"
            >
              重置并恢复
            </button>
            <div className="mt-4 p-3 bg-slate-100 rounded-lg text-left">
               <p className="text-xs font-mono text-slate-500 break-all">
                 Error: {this.state.error?.toString() || 'Unknown Error'}
               </p>
            </div>
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}

// ==========================================
// 2. 零依赖图标组件 (内嵌 SVG)
// 彻底解决图标库版本不兼容导致的白屏问题
// ==========================================
const Icon = ({ path, className = "w-4 h-4", ...props }) => (
  <svg 
    xmlns="http://www.w3.org/2000/svg" 
    viewBox="0 0 24 24" 
    fill="none" 
    stroke="currentColor" 
    strokeWidth="2" 
    strokeLinecap="round" 
    strokeLinejoin="round" 
    className={className}
    {...props}
  >
    {path}
  </svg>
);

const Icons = {
  Calendar: (props) => <Icon {...props} path={<><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></>} />,
  Clock: (props) => <Icon {...props} path={<><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></>} />,
  MapPin: (props) => <Icon {...props} path={<><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></>} />,
  Plus: (props) => <Icon {...props} path={<><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></>} />,
  Trash2: (props) => <Icon {...props} path={<><polyline points="3 6 5 6 21 6"></polyline><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path><line x1="10" y1="11" x2="10" y2="17"></line><line x1="14" y1="11" x2="14" y2="17"></line></>} />,
  X: (props) => <Icon {...props} path={<><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></>} />,
  User: (props) => <Icon {...props} path={<><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></>} />,
  Loader2: (props) => <Icon {...props} className={`${props.className || 'w-4 h-4'} animate-spin`} path={<><path d="M21 12a9 9 0 1 1-6.219-8.56"></path></>} />,
  FileText: (props) => <Icon {...props} path={<><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></>} />,
  Sparkles: (props) => <Icon {...props} path={<><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"></path></>} />,
  CheckCircle: (props) => <Icon {...props} path={<><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></>} />,
  ArrowDown: (props) => <Icon {...props} path={<><line x1="12" y1="5" x2="12" y2="19"></line><polyline points="19 12 12 19 5 12"></polyline></>} />,
  Activity: (props) => <Icon {...props} path={<><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></>} />,
  Lightbulb: (props) => <Icon {...props} path={<><line x1="9" y1="18" x2="15" y2="18"></line><line x1="10" y1="22" x2="14" y2="22"></line><path d="M15.09 14c.18-.98.65-1.74 1.41-2.5A4.65 4.65 0 0 0 12 2a4.65 4.65 0 0 0-4.5 9.5c.7.7 1.23 1.52 1.41 2.5"></path></>} />,
  Scissors: (props) => <Icon {...props} path={<><circle cx="6" cy="6" r="3"></circle><circle cx="6" cy="18" r="3"></circle><line x1="20" y1="4" x2="8.12" y2="15.88"></line><line x1="14.47" y1="14.48" x2="20" y2="20"></line><line x1="8.12" y1="8.12" x2="12" y2="12"></line></>} />,
};

// ------------------- 辅助函数工具库 -------------------

const timeToMinutes = (timeStr) => {
  if (!timeStr) return 0;
  const [hours, minutes] = timeStr.split(':').map(Number);
  return hours * 60 + minutes;
};

const minutesToTime = (totalMinutes) => {
  let hours = Math.floor(totalMinutes / 60);
  let minutes = totalMinutes % 60;
  hours = hours % 24; 
  return `${String(hours).padStart(2, '0')}:${String(minutes).padStart(2, '0')}`;
};

const parseDurationToMinutes = (durationStr) => {
  if (!durationStr) return 0;
  let total = 0;
  const hourMatch = durationStr.match(/(\d+(\.\d+)?)\s*(小时|h|hour)/i);
  if (hourMatch) total += parseFloat(hourMatch[1]) * 60;
  const minMatch = durationStr.match(/(\d+)\s*(分钟|min|m|minute)/i);
  if (minMatch) total += parseInt(minMatch[1]);
  if (total === 0 && !isNaN(Number(durationStr))) {
    total = Number(durationStr);
  }
  return Math.floor(total);
};

const formatDuration = (minutes) => {
  if (minutes >= 60) {
    const h = Math.floor(minutes / 60);
    const m = minutes % 60;
    return m > 0 ? `${h}小时${m}分钟` : `${h}小时`;
  }
  return `${minutes}分钟`;
};

// ------------------- 主应用组件 -------------------

const SmartScheduleApp = () => {
  const [tasks, setTasks] = useState([
    { id: 1, time: '09:00', title: '晨间例会', location: '会议室 A', type: 'manual', duration: '30分钟', details: '' },
    { id: 2, time: '12:00', title: '午餐休息', location: '餐厅', type: 'rest', duration: '1小时', details: '' },
    { id: 3, time: '13:00', title: '项目研发', location: '工位', type: 'manual', duration: '2小时', details: '核心模块编码' },
  ]);

  const [activeTab, setActiveTab] = useState('manual'); 
  const [loading, setLoading] = useState(false);
  const [apiKey, setApiKey] = useState(''); 
  const [error, setError] = useState('');
  const [processingTaskId, setProcessingTaskId] = useState(null);
  
  const [analysisResult, setAnalysisResult] = useState(null);
  const [analyzing, setAnalyzing] = useState(false);

  const [insertTarget, setInsertTarget] = useState(null); 
  const [insertMode, setInsertMode] = useState('manual'); 
  
  const [insertForm, setInsertForm] = useState({
    title: '',
    duration: 30,
    location: '',
    aiPrompt: ''
  });

  const [manualInput, setManualInput] = useState({
    time: '',
    title: '',
    location: '',
    duration: 30
  });
  
  const [aiInput, setAiInput] = useState('');
  const [startTime, setStartTime] = useState('09:00');

  const bgImage = 'https://images.unsplash.com/photo-1493246507139-91e8fad9978e?ixlib=rb-4.0.3&auto=format&fit=crop&w=2000&q=80';

  // ------------------- 处理函数 -------------------

  const handleManualSubmit = (e) => {
    e.preventDefault();
    if (!manualInput.time || !manualInput.title) return;

    const newTask = {
      id: Date.now(),
      time: manualInput.time,
      title: manualInput.title,
      location: manualInput.location || '未指定地点',
      type: 'manual',
      duration: formatDuration(manualInput.duration),
      details: ''
    };

    const updatedTasks = [...tasks, newTask].sort((a, b) => a.time.localeCompare(b.time));
    setTasks(updatedTasks);
    setManualInput({ time: '', title: '', location: '', duration: 30 });
    setAnalysisResult(null);
  };

  const deleteTask = (id) => {
    setTasks(tasks.filter(t => t.id !== id));
    setAnalysisResult(null);
  };

  const handleSmartFill = async () => {
    if (!manualInput.title) return;
    setLoading(true);
    const keyToUse = apiKey || "";

    const systemPrompt = `提取时间(time, HH:MM), 地点(location), 时长(duration, int), 标题(title)。返回JSON。`;

    try {
      const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-09-2025:generateContent?key=${keyToUse}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            contents: [{ parts: [{ text: `分析: "${manualInput.title}"` }] }],
            systemInstruction: { parts: [{ text: systemPrompt }] },
            generationConfig: { responseMimeType: "application/json" }
        })
      });
      
      const data = await response.json();
      const text = data.candidates?.[0]?.content?.parts?.[0]?.text;
      if (!text) throw new Error("No text");
      const result = JSON.parse(text.replace(/```json|```/g, '').trim());

      setManualInput({
        time: result.time || manualInput.time,
        title: result.title || manualInput.title,
        location: result.location || manualInput.location,
        duration: result.duration || 30
      });
      setError('');

    } catch (e) {
      console.warn("Smart Fill failed", e);
      setError("AI 识别失败，请检查 Key");
    } finally {
      setLoading(false);
    }
  };

  const handleAnalyzeSchedule = async () => {
    if (tasks.length === 0) return;
    setAnalyzing(true);
    const keyToUse = apiKey || "";

    const systemPrompt = `分析日程JSON。给出summary(点评)和suggestion(建议)。返回JSON。`;
    const simplifiedTasks = tasks.map(t => ({ time: t.time, title: t.title, duration: t.duration }));

    try {
      const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-09-2025:generateContent?key=${keyToUse}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            contents: [{ parts: [{ text: `数据: ${JSON.stringify(simplifiedTasks)}` }] }],
            systemInstruction: { parts: [{ text: systemPrompt }] },
            generationConfig: { responseMimeType: "application/json" }
        })
      });
      
      const data = await response.json();
      const text = data.candidates?.[0]?.content?.parts?.[0]?.text;
      if (!text) throw new Error("No text");
      const result = JSON.parse(text.replace(/```json|```/g, '').trim());

      setAnalysisResult(result);
    } catch (e) {
      setAnalysisResult({
        summary: "演示模式：日程安排得当。",
        suggestion: "注意劳逸结合。"
      });
    } finally {
      setAnalyzing(false);
    }
  };

  const handleInsertManual = () => {
    if (!insertForm.title || !insertTarget) return;

    const targetIndex = tasks.findIndex(t => t.id === insertTarget.id);
    if (targetIndex === -1) return;

    const prevTask = tasks[targetIndex];
    const prevTaskDurationMins = parseDurationToMinutes(prevTask.duration) || 30;
    const prevTaskStartTimeMins = timeToMinutes(prevTask.time);
    const newTaskStartTimeMins = prevTaskStartTimeMins + prevTaskDurationMins;
    
    const newTask = {
      id: Date.now(),
      time: minutesToTime(newTaskStartTimeMins),
      title: insertForm.title,
      location: insertForm.location || '未指定',
      type: 'manual',
      duration: formatDuration(insertForm.duration),
      details: ''
    };

    const shiftAmount = insertForm.duration;
    const beforeTasks = tasks.slice(0, targetIndex + 1);
    const afterTasks = tasks.slice(targetIndex + 1).map(t => {
      const originalTimeMins = timeToMinutes(t.time);
      return {
        ...t,
        time: minutesToTime(originalTimeMins + shiftAmount)
      };
    });

    setTasks([...beforeTasks, newTask, ...afterTasks]);
    setInsertTarget(null);
    setInsertForm({ title: '', duration: 30, location: '', aiPrompt: '' });
    setAnalysisResult(null);
  };

  const handleInsertAI = async () => {
    if (!insertForm.aiPrompt.trim() || !insertTarget) return;
    setLoading(true);
    setError('');
    const keyToUse = apiKey || ""; 

    const simplifiedTasks = tasks.map(({ id, details, ...rest }) => rest);
    const userPrompt = `日程: ${JSON.stringify(simplifiedTasks)}. 插入: "${insertTarget.title}" (${insertTarget.time}) 后，${insertForm.aiPrompt}。`;
    const systemPrompt = `智能日程助手。插入新任务并顺延后续。返回纯JSON数组。`;

    try {
      const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-09-2025:generateContent?key=${keyToUse}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          contents: [{ parts: [{ text: userPrompt }] }],
          systemInstruction: { parts: [{ text: systemPrompt }] },
          generationConfig: { responseMimeType: "application/json" }
        })
      });

      const data = await response.json();
      const generatedText = data.candidates?.[0]?.content?.parts?.[0]?.text;
      if (!generatedText) throw new Error("Fail");
      const parsedSchedule = JSON.parse(generatedText.replace(/```json|```/g, '').trim());
      
      const newTasks = parsedSchedule.map((t, index) => ({ ...t, id: Date.now() + index, details: '' }));
      setTasks(newTasks);
      setInsertTarget(null);
      setInsertForm({ ...insertForm, aiPrompt: '' });
      setAnalysisResult(null);

    } catch (err) {
      setError('AI 请求失败，请检查 Key。');
    } finally {
      setLoading(false);
    }
  };

  const generateFullAISchedule = async () => {
    if (!aiInput.trim()) { setError('请输入任务列表'); return; }
    setLoading(true);
    setError(''); 
    setAnalysisResult(null);

    const keyToUse = apiKey || "";
    const systemPrompt = `日程助手。根据任务清单生成日程JSON。开始时间:${startTime}。含休息。`;
    
    try {
      const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-09-2025:generateContent?key=${keyToUse}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            contents: [{ parts: [{ text: `任务: ${aiInput}` }] }],
            systemInstruction: { parts: [{ text: systemPrompt }] },
            generationConfig: { responseMimeType: "application/json" }
        })
      });

      const data = await response.json();
      const text = data.candidates?.[0]?.content?.parts?.[0]?.text;
      if (!text) throw new Error("Fail");
      const json = JSON.parse(text.replace(/```json|```/g, '').trim());
      
      setTasks(json.map((t, i) => ({ ...t, id: Date.now() + i, details: '' })));
      setAiInput('');
    } catch(e) {
      const startMins = timeToMinutes(startTime);
      const demoTasks = [
        { id: Date.now(), time: startTime, title: '演示任务 (API受限)', location: '办公室', type: 'manual', duration: '45分钟', details: '' },
        { id: Date.now() + 1, time: minutesToTime(startMins + 45), title: '休息', location: '休息区', type: 'rest', duration: '15分钟', details: '' }
      ];
      setTasks(demoTasks);
      setError('提示: API 调用受限，已加载演示数据。');
    } finally {
      setLoading(false);
    }
  };

  const handleSmartBreakdown = async (task) => {
    setProcessingTaskId(task.id);
    setTimeout(() => setProcessingTaskId(null), 500);
  };

  const handleGenerateDetails = async (task) => {
    setProcessingTaskId(task.id);
    const keyToUse = apiKey || "";
    const systemPrompt = `私人助理。生成执行清单。Markdown列表。50字内。`;

    try {
        const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-09-2025:generateContent?key=${keyToUse}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                contents: [{ parts: [{ text: `任务: ${task.title}` }] }],
                systemInstruction: { parts: [{ text: systemPrompt }] }
            })
        });
        const data = await response.json();
        const detailsText = data.candidates?.[0]?.content?.parts?.[0]?.text;
        setTasks(tasks.map(t => t.id === task.id ? { ...t, details: detailsText } : t));
    } catch (e) {
        setTasks(tasks.map(t => t.id === task.id ? { ...t, details: "**演示详情**\n- 确认需求\n- 执行任务" } : t));
    } finally {
        setProcessingTaskId(null);
    }
  };

  return (
    <div className="min-h-screen font-sans relative text-slate-800 overflow-x-hidden">
      
      {/* 背景层 */}
      <div className="fixed inset-0 z-0">
          <div className="absolute inset-0 bg-cover bg-center" style={{ backgroundImage: `url("${bgImage}")` }} />
          <div className="absolute inset-0 bg-white/50 backdrop-blur-md" />
      </div>

      {/* 顶部导航 */}
      <header className="fixed top-0 left-0 right-0 bg-white/70 backdrop-blur-md border-b border-white/50 shadow-sm z-50">
          <div className="max-w-3xl mx-auto px-6 h-16 flex items-center justify-between">
            <div className="flex items-center gap-3">
                <div className="bg-indigo-600 p-2 rounded-xl text-white shadow-lg shadow-indigo-200/50">
                    <Icons.Calendar className="w-5 h-5" />
                </div>
                <h1 className="text-xl font-bold text-slate-800 tracking-tight">
                    智能日程管家
                </h1>
            </div>
            <div className="flex items-center gap-2 bg-white/60 p-1.5 rounded-full border border-white/50">
                <input type="password" placeholder="API Key" className="text-xs bg-transparent border-none px-2 w-20 focus:w-32 outline-none text-slate-600 font-medium"
                  value={apiKey} onChange={e => setApiKey(e.target.value)} />
            </div>
          </div>
      </header>

      {/* 主要内容 */}
      <main className="relative z-10 max-w-3xl mx-auto px-6 pt-28 pb-32 space-y-10">
        
        {/* 输入卡片 */}
        <section className="bg-white/70 backdrop-blur-xl rounded-[2rem] shadow-xl shadow-indigo-100/40 border border-white/60 overflow-hidden relative group">
          <div className="p-6 pb-0">
            <div className="bg-slate-100/50 p-1.5 rounded-2xl flex w-full relative border border-white/50 shadow-inner">
                <button onClick={() => setActiveTab('manual')}
                className={`flex-1 py-3 rounded-xl text-sm font-bold flex items-center justify-center gap-2 transition-all ${activeTab === 'manual' ? 'bg-white text-indigo-600 shadow-md' : 'text-slate-500'}`}>
                <Icons.Plus className="w-4 h-4" /> 普通添加
                </button>
                <button onClick={() => setActiveTab('ai')}
                className={`flex-1 py-3 rounded-xl text-sm font-bold flex items-center justify-center gap-2 transition-all ${activeTab === 'ai' ? 'bg-white text-purple-600 shadow-md' : 'text-slate-500'}`}>
                <Icons.Sparkles className="w-4 h-4" /> AI 自动规划
                </button>
            </div>
          </div>

          <div className="p-6 pt-6">
            {activeTab === 'manual' ? (
              <form onSubmit={handleManualSubmit} className="flex flex-col gap-6">
                <div className="flex gap-4 flex-col sm:flex-row">
                   <div className="w-full sm:w-1/3 space-y-2">
                    <label className="text-xs font-bold text-slate-500 uppercase">开始时间</label>
                    <div className="relative">
                        <Icons.Clock className="w-4 h-4 absolute left-3.5 top-3.5 text-slate-400" />
                        <input type="time" required className="w-full pl-10 pr-4 py-3 bg-white/50 border border-slate-200/80 rounded-xl text-sm font-semibold outline-none shadow-sm" 
                           value={manualInput.time} onChange={e => setManualInput({...manualInput, time: e.target.value})} />
                    </div>
                   </div>
                   
                   <div className="flex-1 space-y-2">
                    <label className="text-xs font-bold text-slate-500 uppercase">事项内容 (或输入自然语言)</label>
                    <div className="relative flex gap-2">
                        <input type="text" required placeholder="例如: 下午3点开会" 
                            className="flex-1 px-4 py-3 bg-white/50 border border-slate-200/80 rounded-xl text-sm font-semibold outline-none shadow-sm"
                            value={manualInput.title} onChange={e => setManualInput({...manualInput, title: e.target.value})} />
                        <button type="button" onClick={handleSmartFill} disabled={loading || !manualInput.title}
                            className="px-3 bg-indigo-500 text-white rounded-xl shadow-md flex items-center justify-center disabled:opacity-50">
                            {loading ? <Icons.Loader2 className="w-5 h-5 animate-spin"/> : <Icons.CheckCircle className="w-5 h-5"/>}
                        </button>
                    </div>
                   </div>
                </div>

                <div className="flex gap-4 flex-col sm:flex-row">
                    <div className="w-full sm:w-1/3 space-y-2">
                        <label className="text-xs font-bold text-slate-500 uppercase">时长 (分钟)</label>
                        <div className="relative">
                            <Icons.Clock className="w-4 h-4 absolute left-3.5 top-3.5 text-slate-400"/>
                            <input type="number" className="w-full pl-10 pr-4 py-3 bg-white/50 border border-slate-200/80 rounded-xl text-sm font-semibold outline-none shadow-sm"
                                value={manualInput.duration} onChange={e => setManualInput({...manualInput, duration: parseInt(e.target.value) || 0})} 
                            />
                        </div>
                    </div>
                    <div className="flex-1 space-y-2">
                        <label className="text-xs font-bold text-slate-500 uppercase">地点 (可选)</label>
                        <div className="relative">
                            <Icons.MapPin className="w-4 h-4 absolute left-3.5 top-3.5 text-slate-400"/>
                            <input type="text" className="w-full pl-10 pr-4 py-3 bg-white/50 border border-slate-200/80 rounded-xl text-sm font-semibold outline-none shadow-sm"
                                placeholder="地点" value={manualInput.location} onChange={e => setManualInput({...manualInput, location: e.target.value})} 
                            />
                        </div>
                    </div>
                </div>

                <div className="flex justify-end pt-2">
                    <button type="submit" className="px-8 py-3 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl text-sm font-bold shadow-lg">添加日程</button>
                </div>
              </form>
            ) : (
              <div className="flex flex-col gap-5">
                 <div className="relative">
                    <textarea placeholder="输入所有任务..." className="w-full p-5 bg-white/50 border border-slate-200/80 rounded-2xl text-sm font-medium h-32 resize-none outline-none shadow-inner"
                        value={aiInput} onChange={e => setAiInput(e.target.value)} />
                 </div>
                 <div className="flex justify-between items-center bg-slate-50/50 p-2.5 rounded-xl border border-slate-100/80">
                    <div className="flex items-center gap-3 text-sm text-slate-600 px-3">
                       <span className="font-bold text-slate-400 text-xs uppercase">起始时间</span>
                       <input type="time" value={startTime} onChange={e => setStartTime(e.target.value)} className="bg-white border border-slate-200 rounded-lg px-2 py-1 text-xs font-bold outline-none shadow-sm"/>
                    </div>
                    <button onClick={generateFullAISchedule} disabled={loading} className="px-6 py-2.5 bg-purple-600 text-white rounded-xl text-sm font-bold shadow-lg flex items-center gap-2 disabled:opacity-70">
                       {loading ? <Icons.Loader2 className="w-4 h-4 animate-spin"/> : <Icons.User className="w-4 h-4"/>} 智能生成
                    </button>
                 </div>
              </div>
            )}
            {error && (
                <div className="mt-5 text-xs font-medium text-amber-700 bg-amber-50/90 p-4 rounded-xl border border-amber-100">{error}</div>
            )}
          </div>
        </section>

        {/* 日程列表 */}
        <section>
          <div className="flex items-center justify-between px-1 mb-8">
            <h2 className="text-xl font-bold text-slate-800 flex items-center gap-3">
              <span className="bg-white/80 border border-white p-2 rounded-xl text-indigo-600 shadow-sm"><Icons.Calendar className="w-5 h-5" /></span>
              今日安排
            </h2>
            <div className="flex gap-2">
                <button onClick={handleAnalyzeSchedule} disabled={analyzing || tasks.length === 0}
                    className="flex items-center gap-2 px-4 py-1.5 bg-white/60 border border-white/50 rounded-full text-xs font-bold text-slate-600 hover:bg-white transition-all disabled:opacity-50">
                    {analyzing ? <Icons.Loader2 className="w-3.5 h-3.5 animate-spin"/> : <Icons.Activity className="w-3.5 h-3.5"/>} AI 诊断
                </button>
                <div className="text-xs font-bold text-slate-500 bg-white/60 px-4 py-1.5 rounded-full border border-white/50 shadow-sm">{tasks.length} 项</div>
            </div>
          </div>

          {analysisResult && (
              <div className="mb-6 bg-indigo-50 border border-indigo-100 p-5 rounded-2xl shadow-sm relative">
                  <div className="flex gap-4 relative z-10">
                      <div className="bg-white p-2 rounded-xl shadow-sm h-fit"><Icons.Lightbulb className="w-5 h-5 text-amber-500" /></div>
                      <div>
                          <h4 className="font-bold text-slate-800 mb-1">分析报告</h4>
                          <p className="text-sm text-slate-600 mb-2 font-medium">{analysisResult.summary}</p>
                          <div className="text-xs text-indigo-600 bg-white/60 px-3 py-2 rounded-lg border border-indigo-100 inline-block font-semibold">💡 {analysisResult.suggestion}</div>
                      </div>
                      <button onClick={() => setAnalysisResult(null)} className="absolute top-0 right-0 p-2 text-slate-400"><Icons.X className="w-4 h-4" /></button>
                  </div>
              </div>
          )}

          <div className="relative space-y-8 pl-2">
             <div className="absolute left-[94px] sm:left-[112px] top-4 bottom-4 w-0.5 bg-slate-400/20 z-0"></div>

             {tasks.map((task) => (
                <div key={task.id} className="relative z-10 group">
                   <div className={`flex items-stretch gap-6 sm:gap-8 transition-all ${task.type === 'rest' ? '' : ''}`}>
                      <div className="w-[70px] sm:w-[90px] pt-1 text-right shrink-0 flex flex-col items-end gap-1">
                         <div className="text-2xl font-black text-slate-800 leading-none font-sans drop-shadow-sm">
                            {task.time.split(':')[0]}<span className="text-slate-400 text-lg align-top">:</span>{task.time.split(':')[1]}
                         </div>
                         <div className="text-[10px] font-bold text-slate-500 uppercase tracking-widest bg-white/40 px-1 rounded">
                            {task.duration.replace(/分钟/g, ' min').replace(/小时/g, ' hr')}
                         </div>
                      </div>

                      <div className="relative flex flex-col items-center pt-2.5">
                         <div className={`w-3.5 h-3.5 rounded-full border-[3px] z-10 bg-white shadow-sm ${task.type === 'rest' ? 'border-amber-400' : 'border-indigo-500'}`}></div>
                      </div>

                      <div className={`flex-1 rounded-[1.25rem] border transition-all relative overflow-hidden ${task.type === 'rest' ? 'bg-amber-50/80 border-amber-100/60' : 'bg-white/70 border-white/60'} shadow-sm`}>
                         <div className={`absolute left-0 top-0 bottom-0 w-1.5 ${task.type === 'rest' ? 'bg-amber-300' : 'bg-indigo-500'}`}></div>
                         <div className="p-5 sm:p-6">
                            <div className="flex justify-between items-start gap-4">
                               <div className="w-full space-y-3">
                                  <div className="flex items-start justify-between">
                                      <div className="space-y-1.5">
                                          <h3 className={`font-bold text-lg leading-snug ${task.type === 'rest' ? 'text-amber-900' : 'text-slate-800'}`}>{task.title}</h3>
                                          <div className="flex items-center gap-2 text-xs font-semibold text-slate-500">
                                            <div className="flex items-center gap-1 bg-white/60 px-2 py-0.5 rounded-md border border-slate-200/50">
                                                <Icons.MapPin className="w-3 h-3" /> {task.location || "无地点"}
                                            </div>
                                          </div>
                                      </div>
                                      <div className="flex items-center gap-1 opacity-0 group-hover:opacity-100 transition-all">
                                          {task.type !== 'rest' && !processingTaskId && (
                                              <div className="flex items-center bg-white/90 border border-slate-100 rounded-xl shadow-sm p-1">
                                                <button onClick={() => handleSmartBreakdown(task)} className="p-2 text-slate-400 hover:text-purple-600 rounded-lg"><Icons.Scissors className="w-4 h-4" /></button>
                                                <button onClick={() => handleGenerateDetails(task)} className="p-2 text-slate-400 hover:text-blue-600 rounded-lg"><Icons.FileText className="w-4 h-4" /></button>
                                                <button onClick={() => setInsertTarget(task)} className="p-2 text-indigo-400 hover:text-indigo-600 rounded-lg"><Icons.ArrowDown className="w-4 h-4" /></button>
                                              </div>
                                          )}
                                          <button onClick={() => deleteTask(task.id)} className="ml-2 p-2 text-slate-400 hover:text-red-500 bg-white/50 rounded-xl"><Icons.Trash2 className="w-4 h-4" /></button>
                                      </div>
                                  </div>
                                  {task.details && (
                                      <div className="relative mt-2">
                                          <div className="text-sm text-slate-600 bg-purple-50/60 p-4 rounded-xl border border-purple-100/50">
                                              <div className="whitespace-pre-wrap leading-relaxed font-medium">{task.details}</div>
                                          </div>
                                      </div>
                                  )}
                               </div>
                            </div>
                         </div>
                      </div>
                   </div>
                   
                   {insertTarget && insertTarget.id === task.id && (
                     <div className="ml-[90px] sm:ml-[112px] mt-4 mb-8 p-1 bg-indigo-500/20 rounded-2xl shadow-xl">
                        <div className="bg-white/95 rounded-xl p-5">
                            <div className="flex justify-between items-center mb-5 border-b border-slate-100 pb-3">
                                <h4 className="text-sm font-bold text-slate-800">插入新任务</h4>
                                <button onClick={() => setInsertTarget(null)} className="text-slate-300"><Icons.X className="w-4 h-4"/></button>
                            </div>
                            <div className="flex bg-slate-50/80 p-1 rounded-xl mb-5 text-xs font-bold border border-slate-100">
                                <button className={`flex-1 py-2 rounded-lg ${insertMode==='manual'?'bg-white shadow text-indigo-600':'text-slate-400'}`} onClick={()=>setInsertMode('manual')}>手动</button>
                                <button className={`flex-1 py-2 rounded-lg ${insertMode==='ai'?'bg-white shadow text-purple-600':'text-slate-400'}`} onClick={()=>setInsertMode('ai')}>AI</button>
                            </div>
                            {insertMode === 'manual' ? (
                                <div className="space-y-4">
                                    <input autoFocus className="w-full p-3 bg-slate-50/50 border rounded-xl text-sm" placeholder="任务名称" value={insertForm.title} onChange={e=>setInsertForm({...insertForm, title:e.target.value})}/>
                                    <div className="flex gap-4">
                                        <input type="number" className="w-full p-3 bg-slate-50/50 border rounded-xl text-sm" placeholder="时长(分)" value={insertForm.duration} onChange={e=>setInsertForm({...insertForm, duration:parseInt(e.target.value)||0})}/>
                                        <input className="w-full p-3 bg-slate-50/50 border rounded-xl text-sm" placeholder="地点" value={insertForm.location} onChange={e=>setInsertForm({...insertForm, location:e.target.value})}/>
                                    </div>
                                    <button onClick={handleInsertManual} className="w-full py-3 bg-indigo-600 text-white rounded-xl font-bold">确认插入</button>
                                </div>
                            ) : (
                                <div className="space-y-4">
                                    <textarea className="w-full p-4 bg-purple-50/30 border border-purple-100 rounded-xl text-sm h-20" placeholder="AI 描述..." value={insertForm.aiPrompt} onChange={e=>setInsertForm({...insertForm, aiPrompt:e.target.value})}/>
                                    <button onClick={handleInsertAI} disabled={loading} className="w-full py-3 bg-purple-600 text-white rounded-xl font-bold flex justify-center items-center gap-2">{loading?<Icons.Loader2 className="animate-spin"/>:<Icons.User/>} AI 生成</button>
                                </div>
                            )}
                        </div>
                   </div>
                   )}
                </div>
             ))}
          </div>
        </section>
      </main>
    </div>
  );
};

// ==========================================
// 3. 根组件包装 (HOC 模式)
// 确保 ErrorBoundary 包裹整个应用逻辑
// ==========================================
const AppWithErrorBoundary = () => (
  <ErrorBoundary>
    <SmartScheduleApp />
  </ErrorBoundary>
);

export default AppWithErrorBoundary;