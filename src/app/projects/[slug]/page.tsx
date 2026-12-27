import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Reel } from "@/components/media/reel";
import { GameDownload } from "@/components/work/game-download";
import { WorkBehind } from "@/components/work/work-behind";
import { WorkDoes } from "@/components/work/work-does";
import { WorkFront } from "@/components/work/work-front";
import { WorkScreens } from "@/components/work/work-screens";
import { JsonLd } from "@/components/seo/json-ld";
import { pageMeta } from "@/content/meta";
import { workSchema } from "@/content/schema";
import { takes } from "@/content/takes";
import { allWork, findWork } from "@/content/work";

interface Props {
  params: Promise<{ slug: string }>;
}

export const dynamicParams = false;

export const generateStaticParams = () => allWork.map(({ slug }) => ({ slug }));

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const work = findWork((await params).slug);
  if (!work) return {};
  return pageMeta({
    title: work.name,
    description: work.line,
    path: `/projects/${work.slug}`,
    share: work.slug,
    alt: `The shadow puppet that plays ${work.name}, beside its name.`,
  });
}

export default async function WorkPage({ params }: Props) {
  const { slug } = await params;
  const work = findWork(slug);
  if (!work) notFound();
  const next = allWork[(allWork.indexOf(work) + 1) % allWork.length];
  return (
    <article className="work" data-scene="figure">
      <JsonLd data={workSchema(work)} />
      <WorkFront work={work} />
      {slug === "titik-malam" && (
        <>
          <div className="work-reel">
            <Reel takes={takes} name={work.name} />
          </div>
          <GameDownload />
        </>
      )}
      <WorkScreens work={work} />
      <WorkDoes work={work} />
      <WorkBehind work={work} next={next} />
    </article>
  );
}
