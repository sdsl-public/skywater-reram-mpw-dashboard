/* Public configuration only. Never place tokens, PDK files or internal URLs here. */
window.DASHBOARD_CONFIG = Object.freeze({
  repository: 'sdsl-public/skywater-reram-mpw-dashboard',
  title: 'SkyWater ReRAM MPW',
  timezone: 'Asia/Seoul',
  // Fallback Drive URL; Actions Repository Variable GOOGLE_DRIVE_URL takes priority.
  // Set variable OFF to hide the button. Without a variable, use this public fallback (null hides it).
  googleDriveUrl: 'https://drive.google.com/drive/folders/1MBKVo-5BDSqVrxOR_9UZJvSHJ8kF_3ux?usp=sharing',
  // Public team members: {name: 'Name', role: 'Role'}. Leave empty until confirmed.
  projectTeam: [
    { name: 'Min-Hwi Kim', role: 'Project Manager' },
    { name: 'Suhan Kim', role: 'Project Advisor' },
    { name: 'Hyoseob Kim', role: 'Project Advisor' },
    { name: 'Wonki Hong', role: 'Circuit Design' },
    { name: 'Junha Jang', role: 'Device Modeling' },
    { name: 'Seung Hwan Jeong', role: 'Layout & Verification' },
    { name: 'Hyeon Seong Cho', role: 'Characterization & Analysis' },
  ],
  // Public website links shown below the dashboard update panels.
  // Edit/add/remove entries using {name, url, description (optional)}.
  projectLinks: [
    {name: 'SkyWater SKY130 PDK', url: 'https://skywater-pdk.readthedocs.io/en/main/index.html', description: 'https://skywater-pdk.readthedocs.io/en/main/index.html'},
    {name: 'SkyWater ReRAM 130nm PDK', url: 'https://sky130-fd-pr-reram.readthedocs.io/en/latest/index.html', description: 'https://sky130-fd-pr-reram.readthedocs.io/en/latest/index.html'},
  ],
  // Fixed public project window. Individual Issue dates are not rewritten.
  projectStart: '2026-10-01',
  projectEnd: '2027-09-30',
  targetDate: null,
  projectUrl: null,
  phases: [
    {id: '01', title: '자료조사∙기획', en: 'Research & planning', color: '#c8e9a3', color2: '#86c3a1'},
    {id: '02', title: 'PDK·설계 환경', en: 'PDK & design environment', color: '#a9ddae', color2: '#70bfb5'},
    {id: '03', title: 'RTL·회로·어레이 설계', en: 'RTL, Circuit & Array Design', color: '#84d2ba', color2: '#669cac'},
    {id: '04', title: '레이아웃·검증', en: 'Layout & verification', color: '#89c7bb', color2: '#7e9bb0'},
    {id: '05', title: '테이프아웃·제작', en: 'Tape-out & fabrication', color: '#a4c0b6', color2: '#8399ae'},
    {id: '06', title: '측정·결과 분석', en: 'Characterization & analysis', color: '#b8ccb1', color2: '#91abb4'},
    {id: '00', title: '미분류', en: 'Uncategorized', color: '#a8b1b8', color2: '#697986'}
  ]
});
