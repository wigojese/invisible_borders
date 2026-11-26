const paths:Record<string,string>={
  Screen:'M3 8h18v12H3zM3 8l-1-5 18-2 1 5zM6 3l3 4m4-5 3 4',
  Sport:'M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0m6-1 3-3 4 3-2 4h-4z',
  Ideas:'M9 17c0-3-4-4-4-8a7 7 0 0 1 14 0c0 4-4 5-4 8zm0 4h6',
  'Public life':'M2 8l10-5 10 5zM5 10v8m7-8v8m7-8v8M2 21h20',
  Exploration:'M12 2a10 10 0 1 0 .1 0zm5 5-3 7-7 3 3-7z',
  Science:'M9 3h6m-5 0v7L4 20h16l-6-10V3M7 15h10',
  Medicine:'M9 3h6v6h6v6h-6v6H9v-6H3V9h6z',
  Rulers:'M2 6l5 4 5-7 5 7 5-4-3 12H5zM6 21h12',
  Literature:'M3 4q5-1 9 3 4-4 9-3v14q-5-1-9 3-4-4-9-3zM12 7v14',
  Music:'M9 17V6l11-3v12M9 9l11-3M9 17a3 2 0 1 1-6 0 3 2 0 0 1 6 0m11-2a3 2 0 1 1-6 0 3 2 0 0 1 6 0',
  'Visual arts':'M4 21l3-7L18 3l3 3L10 17zM7 14l3 3',
  Activism:'M3 9h6l11-5v15l-11-5H3zM7 14l2 6h3l-2-5',
  Economics:'M3 21h18M5 17v-4h3v4zm6 0V9h3v8zm6 0V4h3v13z',
  Hot:'M13 2c2 7 7 8 7 13a8 8 0 0 1-16 0c0-3 2-6 5-8l1 4c3-3 3-6 3-9z',
  Warm:'M4 17h16M7 14a5 5 0 0 1 10 0M12 3v3M3 7l3 2m15-2-3 2M8 21h8',
  Cold:'M12 2v20M3 7l18 10M3 17L21 7M9 4l3 3 3-3M9 20l3-3 3 3',
  Era:'M5 3h14M5 21h14M7 3c0 5 1 6 5 9-4 3-5 4-5 9m10-18c0 5-1 6-5 9 4 3 5 4 5 9',
};
export function Stamp({kind}:{kind:string}){
  return <span className={'ink-stamp stamp-'+kind.split(' ')[0].toLowerCase()} aria-hidden="true"><svg viewBox="0 0 24 24"><path d={paths[kind]} fill="none" stroke="currentColor" strokeWidth="2" strokeLinejoin="round" strokeLinecap="round"/></svg></span>;
}
