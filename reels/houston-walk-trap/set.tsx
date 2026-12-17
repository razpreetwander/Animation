// Story set wrapper integrating AirportSet + AUDIO static paths for Remotion
import React from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import {useAirport, AirportSet, type AirportMats} from './airport';
import type {Stage} from './stage';

export const AUDIO: {voice: string | null; bed: string | null} = {
  voice: 'houston-walk-trap/voice.wav',
  bed: 'houston-walk-trap/bed_sfx.wav',
};

export const useSetData = () => useAirport();

type P = {d: AirportMats; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};

export const SetBefore: React.FC<P> = ({d, f, st, tod}) => <AirportSet m={d} f={f} st={st} tod={tod} />;
export const SetAfter: React.FC<P> = () => null;
