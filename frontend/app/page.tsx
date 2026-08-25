'use client';
import { useMemo, useState } from 'react';
import { connect, read, write, EXPLORER } from '../lib/chain';

const voices = [
  { mark: 'I', role: 'TRANSIT DESK', line: 'Night service protects the city after the last bell.', bars: [22, 38, 55, 34, 64, 42, 26] },
  { mark: 'II', role: 'NIGHT WORKERS', line: 'A route is safe only when the people running it are heard.', bars: [58, 30, 46, 68, 39, 52, 31] },
  { mark: 'III', role: 'LOCAL COUNCIL', line: 'Public access must remain legible, funded, and accountable.', bars: [31, 51, 28, 43, 62, 37, 56] },
];

export default function Page() {
  const [id] = useState(() => `chorus-${Date.now()}`);
  const [address, setAddress] = useState('');
  const [chorus, setChorus] = useState<any>();
  const [message, setMessage] = useState('The score is ready for three independently sourced voices.');
  const [tx, setTx] = useState('');
  const [busy, setBusy] = useState(false);
  const [activeVoice, setActiveVoice] = useState(0);
  const stage = chorus ? (chorus.status === 'OPEN' || chorus.status === 'UNCONVENED' ? 1 : 2) : 0;
  const progress = stage === 0 ? 18 : stage === 1 ? 58 : 100;
  const shortAddress = useMemo(() => address ? `${address.slice(0, 6)}…${address.slice(-4)}` : '', [address]);

  async function connectWallet() {
    try { setBusy(true); setMessage('Opening your wallet…'); setAddress(await connect()); setMessage('Wallet connected. The conductor can now freeze the score.'); }
    catch (error: any) { setMessage(error?.shortMessage || error?.message || 'Wallet connection was cancelled.'); }
    finally { setBusy(false); }
  }

  async function act() {
    if (busy) return;
    try {
      setBusy(true);
      if (!address) { setMessage('Connect your wallet before writing the score on-chain.'); return; }
      let hash: string;
      if (!chorus) {
        setMessage('Freezing three voices and their public sources…');
        hash = await write('convene', [id, 'Should the night route remain open?', ['Transit desk', 'Night workers', 'Neighbourhood council'], ['https://www.gutenberg.org/cache/epub/11/pg11.txt', 'https://www.gutenberg.org/cache/epub/84/pg84.txt', 'https://www.gutenberg.org/cache/epub/1342/pg1342.txt'], 2n]);
      } else {
        setMessage('Independent validators are reading every source…');
        hash = await write('lock_refrain', [id]);
      }
      setTx(hash); setChorus(await read('get_chorus', [id])); setMessage('Consensus state is now written into the public score.');
    } catch (error: any) { setMessage(error?.shortMessage || error?.message || 'The transaction needs attention.'); }
    finally { setBusy(false); }
  }

  return <main>
    <header className="topbar">
      <div className="brand"><span className="brandMark">CL</span><b>CHORUS / LOCK</b></div>
      <div className="network"><i /> GENLAYER · BRADBURY</div>
      <button className="wallet" onClick={connectWallet} disabled={busy}>{shortAddress || 'CONNECT WALLET'}</button>
    </header>
    <section className="question">
      <div className="eyebrow"><span>PUBLIC SCORE</span><span>{id}</span><span>3 SOURCES FROZEN</span></div>
      <h1>Can many voices<br /><em>hold one refrain?</em></h1>
      <div className="introRow"><p>Every voice carries its own public source. The conductor cannot choose who agreed; validators read the evidence and calculate the chorus.</p><div className="phase"><small>CONSENSUS PHASE</small><strong>0{stage + 1} / 03</strong></div></div>
      <div className="meter"><i style={{ width: `${progress}%` }} /></div>
      <div className="meterLabels"><span>SCORE FROZEN</span><span>SOURCES READ</span><span>REFRAIN LOCKED</span></div>
    </section>
    <section className="score" aria-label="Frozen public voices">
      {voices.map((voice, index) => <button key={voice.role} className={activeVoice === index ? 'on' : ''} onClick={() => setActiveVoice(index)}>
        <div className="voiceTop"><em>{voice.mark}</em><small>VOICE 0{index + 1}</small></div><h3>{voice.role}</h3><p>“{voice.line}”</p>
        <div className="wave" aria-hidden="true">{voice.bars.map((height, bar) => <i key={bar} style={{ height }} />)}</div><footer><span>PUBLIC SOURCE</span><b>{index === activeVoice ? 'IN FOCUS' : 'FROZEN'}</b></footer>
      </button>)}
      <aside className="threshold"><small>LOCK RULE</small><strong>2 / 3</strong><p>At least two independently verified voices must align.</p><div className="seal">QUORUM</div></aside>
    </section>
    <section className="refrain">
      <aside><small>ON-CHAIN STATE</small><b>{chorus?.status || 'UNCONVENED'}</b><div><span>ALIGNED</span><strong>{chorus?.aligned?.length || '—'}</strong></div><div><span>DISSENT</span><strong>{chorus?.dissent?.length || '—'}</strong></div><div><span>CONFIDENCE</span><strong>{chorus?.confidence ? `${chorus.confidence}%` : '—'}</strong></div></aside>
      <article><small>THE PUBLIC REFRAIN</small><h2>{chorus?.refrain || 'Not yet sung.'}</h2><p>{message}</p><div className="actions"><button onClick={act} disabled={busy}>{busy ? 'LISTENING…' : chorus ? 'LOCK THE REFRAIN' : 'CONVENE THE CHORUS'}</button>{tx && <a href={`${EXPLORER}/${tx}`} target="_blank" rel="noreferrer">VIEW LIVE TRANSACTION ↗</a>}</div></article>
    </section>
    <footer className="siteFooter"><span>INDEPENDENT SOURCES</span><span>DETERMINISTIC TALLY</span><span>PUBLICLY INSPECTABLE</span></footer>
  </main>;
}
