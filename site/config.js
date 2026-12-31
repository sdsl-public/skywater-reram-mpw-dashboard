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
  projectEnd: '2027-08-31',
  targetDate: null,
  projectUrl: null,
  phases: [
    {id: '01', title: '자료조사', en: 'Research', color: '#d6eda3', color2: '#9ed3a1', confirmed: true},
    {id: '02', title: 'PDK·설계 환경', en: 'PDK & design environment', color: '#b5e0ab', color2: '#7cc4b6', confirmed: true},
    {id: '03', title: 'My Chip', en: 'My Chip', color: '#a9d4e6', color2: '#86a2d4'},
    {id: '04', title: 'RTL·회로·어레이 설계', en: 'RTL, Circuit & Array Design', color: '#93d6bb', color2: '#729fb3'},
    {id: '05', title: '레이아웃·검증', en: 'Layout & verification', color: '#8fcabd', color2: '#839ab8'},
    {id: '00', title: '미분류', en: 'Uncategorized', color: '#a8b1b8', color2: '#697986'}
  ]
});
