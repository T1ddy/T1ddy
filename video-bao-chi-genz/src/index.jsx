import {registerRoot, Composition} from 'remotion';
import {z} from 'zod';
import {Short} from './Short';
import {copy} from './copy';
import T from './timeline.json';
const line = z.object({section: z.string(), press: z.string(), talk: z.string(), reply: z.string()});
const schema = z.object({headline: z.array(z.string()), wrong: z.string(), different: z.string(), posts: z.array(line).length(6), payoff: z.array(z.string()), payoff2: z.array(z.string())});
registerRoot(() => <Composition id="Short" component={Short} schema={schema} defaultProps={copy} durationInFrames={T.total} fps={T.fps} width={1080} height={1920} />);
