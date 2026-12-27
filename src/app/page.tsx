import { Battle } from "@/components/home/battle";
import { Behind } from "@/components/home/behind";
import { Career } from "@/components/home/career";
import { Closing } from "@/components/home/closing";
import { Kingdom } from "@/components/home/kingdom";
import { Nouveau } from "@/components/home/nouveau";
import { Ogmo } from "@/components/home/ogmo";
import { Overture } from "@/components/home/overture";
import { Row } from "@/components/home/row";
import { TitikMalam } from "@/components/home/titik-malam";

export default function HomePage() {
  return (
    <>
      <Overture />
      <Behind />
      <Ogmo />
      <Nouveau />
      <Battle />
      <TitikMalam />
      <Kingdom />
      <Row />
      <Career />
      <Closing />
    </>
  );
}
