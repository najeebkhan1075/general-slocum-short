import React from "react";
import { Composition } from "remotion";
import { GeneralSlocumShort, GENERAL_SLOCUM_FRAMES } from "./videos/general-slocum/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="GeneralSlocumShort" component={GeneralSlocumShort} durationInFrames={GENERAL_SLOCUM_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
