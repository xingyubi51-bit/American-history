import { cn } from "../utils/cn";
import type { Block, Chapter } from "../data/chapters";
import { Reveal } from "./Reveal";

function SayBubbles({ lines, dark }: { lines: string[]; dark?: boolean }) {
  return (
    <div className="my-7 flex flex-col gap-2.5 font-sans-cn">
      {lines.map((line, i) => {
        const idx = line.indexOf(":");
        const who = line.slice(0, idx);
        const text = line.slice(idx + 1);
        const me = who === "你";
        return (
          <div key={i} className={cn("flex items-end gap-2", me && "flex-row-reverse")}>
            <div
              className={cn(
                "flex h-8 w-8 shrink-0 items-center justify-center rounded-full text-xs font-bold",
                me ? "bg-brick text-white" : dark ? "bg-white/20 text-white" : "bg-ink text-paper",
              )}
            >
              {who.slice(0, 2)}
            </div>
            <div
              className={cn(
                "max-w-[78%] rounded-2xl px-4 py-2.5 text-[15px] leading-relaxed shadow-sm",
                me
                  ? "rounded-br-sm bg-brick text-white"
                  : dark
                    ? "rounded-bl-sm bg-white/10 text-white"
                    : "rounded-bl-sm border border-ink/10 bg-white text-ink",
              )}
            >
              {text}
            </div>
          </div>
        );
      })}
    </div>
  );
}

function BlockView({ b, dark }: { b: Block; dark?: boolean }) {
  if (b.k === "p") {
    return <p className="mb-5 text-[17px] leading-[2] md:text-[18px]">{b.t}</p>;
  }
  if (b.k === "aside") {
    return (
      <div
        className={cn(
          "my-7 border-l-4 py-1 pl-5 text-[16px] italic leading-[1.9]",
          dark ? "border-gold text-gold" : "border-brick text-brick",
        )}
      >
        <span className="mr-2 font-sans-cn text-xs font-bold not-italic tracking-widest opacity-70">
          弹幕
        </span>
        {b.t}
      </div>
    );
  }
  return <SayBubbles lines={b.lines.map((l) => l.replace("：", ":"))} dark={dark} />;
}

export function ChapterView({ ch, index }: { ch: Chapter; index: number }) {
  const dark = !!ch.serious;
  return (
    <section
      id={ch.id}
      data-chapter
      className={cn(
        "scroll-mt-4 py-20 md:py-28",
        dark ? "bg-ink text-paper" : index % 2 === 1 ? "bg-paper-dark/40" : "",
      )}
    >
      <div className="mx-auto max-w-2xl px-6">
        <Reveal>
          <div className="relative mb-10">
            <div
              className={cn(
                "pointer-events-none absolute -left-2 -top-10 select-none font-sans-cn text-[88px] font-black leading-none md:text-[120px]",
                dark ? "text-white/5" : "text-ink/[0.05]",
              )}
            >
              {String(index + 1).padStart(2, "0")}
            </div>
            <div
              className={cn(
                "relative font-sans-cn text-sm font-bold tracking-[0.25em]",
                dark ? "text-gold" : "text-brick",
              )}
            >
              {ch.years}
            </div>
            <h2 className="relative mt-3 text-3xl font-black leading-snug md:text-4xl">{ch.title}</h2>
            <div className={cn("mt-5 h-1 w-16", dark ? "bg-gold" : "bg-brick")} />
          </div>
        </Reveal>

        {ch.blocks.map((b, i) => (
          <Reveal key={i}>
            <BlockView b={b} dark={dark} />
          </Reveal>
        ))}

        {ch.fact && (
          <Reveal>
            <div
              className={cn(
                "relative mt-12 rounded-lg border-2 border-dashed p-6 pt-8 font-sans-cn",
                dark ? "border-gold/60 bg-white/5" : "border-ink/30 bg-white/60",
              )}
            >
              <span
                className={cn(
                  "stamp absolute -top-3.5 left-5 inline-block rounded border-2 px-2.5 py-0.5 text-xs font-black tracking-widest",
                  dark ? "border-gold bg-ink text-gold" : "border-brick bg-paper text-brick",
                )}
              >
                {ch.fact.title ?? "史实小档案"}
              </span>
              <ul className="space-y-2.5 text-[14.5px] leading-relaxed">
                {ch.fact.items.map((it, i) => (
                  <li key={i} className="flex gap-2">
                    <span className={dark ? "text-gold" : "text-brick"}>◆</span>
                    <span className={dark ? "text-paper/85" : "text-ink-soft"}>{it}</span>
                  </li>
                ))}
              </ul>
            </div>
          </Reveal>
        )}
      </div>
    </section>
  );
}
