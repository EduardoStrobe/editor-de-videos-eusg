import React from "react";
import { Composition } from "remotion";
import { Corte } from "./Corte";
import { CORTES } from "./cortes";

export const Root: React.FC = () => (
  <>
    {CORTES.map((d) => (
      <Composition key={d.id} id={d.id} component={Corte} durationInFrames={d.duracao} fps={d.fps} width={1080} height={1920} defaultProps={{ d }} />
    ))}
  </>
);

