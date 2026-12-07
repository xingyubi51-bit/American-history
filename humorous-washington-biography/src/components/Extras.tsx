import { useState } from "react";
import { cn } from "../utils/cn";
import { myths, quiz, stats } from "../data/extras";
import { Reveal } from "./Reveal";

export function Stats() {
  return (
    <section className="bg-ink py-20 text-paper">
      <div className="mx-auto max-w-4xl px-6">
        <Reveal>
          <div className="text-center font-sans-cn text-sm font-bold tracking-[0.3em] text-gold">
            你这一生的KPI
          </div>
          <h2 className="mt-3 text-center text-3xl font-black md:text-4xl">用数字看看你都干了什么</h2>
        </Reveal>
        <div className="mt-12 grid grid-cols-2 gap-px overflow-hidden rounded-xl bg-white/10 md:grid-cols-3">
          {stats.map((s, i) => (
            <Reveal key={s.d} delay={i * 70} className="bg-ink p-6 text-center md:p-8">
              <div className="font-sans-cn text-4xl font-black text-gold md:text-5xl">
                {s.n}
                <span className="ml-1 text-lg font-bold text-paper/70">{s.u}</span>
              </div>
              <div className="mt-3 text-sm leading-relaxed text-paper/75">{s.d}</div>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}

function MythCard({ m }: { m: (typeof myths)[number] }) {
  const [open, setOpen] = useState(false);
  const color =
    m.verdict === "真" ? "bg-emerald-700" : m.verdict === "假" ? "bg-brick" : "bg-gold";
  return (
    <button
      onClick={() => setOpen((v) => !v)}
      className="group relative w-full rounded-xl border border-ink/15 bg-white p-6 text-left shadow-sm transition hover:-translate-y-0.5 hover:shadow-md focus:outline-none focus-visible:ring-2 focus-visible:ring-brick"
      aria-expanded={open}
    >
      <div className="font-sans-cn text-[11px] font-bold tracking-[0.25em] text-ink/50">
        传闻
      </div>
      <p className="mt-2 text-[17px] font-bold leading-relaxed">{m.claim}</p>
      {!open ? (
        <div className="mt-4 font-sans-cn text-sm font-bold text-brick">点我翻牌 →</div>
      ) : (
        <div className="pop mt-4 border-t border-dashed border-ink/20 pt-4">
          <div className="flex items-center gap-3">
            <span
              className={cn(
                "stamp inline-block rounded px-3 py-1 font-sans-cn text-lg font-black text-white",
                color,
              )}
            >
              {m.verdict}
            </span>
            <span className="font-bold">{m.title}</span>
          </div>
          <p className="mt-3 font-sans-cn text-[14.5px] leading-relaxed text-ink-soft">{m.explain}</p>
        </div>
      )}
    </button>
  );
}

export function Myths() {
  return (
    <section id="myths" data-chapter className="scroll-mt-4 py-20 md:py-28">
      <div className="mx-auto max-w-4xl px-6">
        <Reveal>
          <div className="font-sans-cn text-sm font-bold tracking-[0.3em] text-brick">辟谣时间</div>
          <h2 className="mt-3 text-3xl font-black md:text-4xl">关于你,有哪些传闻是编的?</h2>
          <p className="mt-4 max-w-xl leading-loose text-ink-soft">
            你去世两百多年了,但仍然在被各种段子“继续服役”。下面这几条,你自己来判:是真是假?
          </p>
        </Reveal>
        <div className="mt-10 grid gap-5 md:grid-cols-2">
          {myths.map((m, i) => (
            <Reveal key={m.claim} delay={(i % 2) * 80}>
              <MythCard m={m} />
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}

export function Quiz() {
  const [pick, setPick] = useState<number | null>(null);
  return (
    <section id="quiz" data-chapter className="scroll-mt-4 bg-paper-dark/50 py-20 md:py-28">
      <div className="mx-auto max-w-2xl px-6">
        <Reveal>
          <div className="font-sans-cn text-sm font-bold tracking-[0.3em] text-brick">互动环节</div>
          <h2 className="mt-3 text-3xl font-black leading-snug md:text-4xl">{quiz.question}</h2>
        </Reveal>
        <div className="mt-8 flex flex-col gap-3 font-sans-cn">
          {quiz.options.map((o, i) => (
            <button
              key={o.label}
              onClick={() => setPick(i)}
              className={cn(
                "rounded-lg border-2 px-5 py-4 text-left text-[16px] font-bold transition focus:outline-none focus-visible:ring-2 focus-visible:ring-brick",
                pick === i
                  ? "border-brick bg-brick text-white"
                  : "border-ink/20 bg-white hover:border-ink/60",
              )}
            >
              {o.label}
            </button>
          ))}
        </div>
        {pick !== null && (
          <div key={pick} className="pop mt-6 rounded-lg border-l-4 border-brick bg-white p-5 leading-loose shadow-sm">
            {quiz.options[pick].result}
          </div>
        )}
      </div>
    </section>
  );
}

export function Ending() {
  return (
    <section className="bg-ink py-24 text-paper md:py-32">
      <div className="mx-auto max-w-2xl px-6">
        <Reveal>
          <div className="font-sans-cn text-sm font-bold tracking-[0.3em] text-gold">结尾</div>
          <h2 className="mt-3 text-3xl font-black leading-snug md:text-4xl">所以你到底图什么?</h2>
        </Reveal>
        <Reveal>
          <p className="mt-8 text-[17px] leading-[2.1] text-paper/90 md:text-[18px]">
            回头看看你这一生:你最想做的事,是回家种地。为了这件事,你打了八年仗,当了八年总统,名字被印在了城市、州、钞票和一座大纪念碑上。
          </p>
          <p className="mt-5 text-[17px] leading-[2.1] text-paper/90 md:text-[18px]">
            全世界的人,一辈子都在抢那把椅子。而你是少数几个站起来,说“不好意思,我回去了”的人。甚至连你的对手乔治三世,都说你是“世界上最伟大的人”。
          </p>
          <p className="mt-5 text-[17px] leading-[2.1] text-paper/90 md:text-[18px]">
            但你自己大概只想回一句:
          </p>
          <p className="mt-6 border-l-4 border-gold pl-5 text-2xl font-black leading-relaxed text-gold md:text-3xl">
            谢谢夸奖。不过我真的得回去看看我的骡子了。
          </p>
        </Reveal>
        <Reveal>
          <p className="mt-16 border-t border-white/15 pt-6 font-sans-cn text-xs leading-relaxed text-paper/50">
            本文为第二人称、吐槽风格的改写,史实部分尽量对照主流史料,但为了好笑和好读,个别细节(如对话)属于合理想象。
            文风参考自 GitHub 仓库 xingyubi51-bit/American-history 中的历史科普字幕稿。
          </p>
        </Reveal>
      </div>
    </section>
  );
}
