import { Component, type ErrorInfo, type ReactNode } from 'react';

type Props = { children: ReactNode };
type State = { failed: boolean };

/** Render failures should reveal a deliberate recovery screen rather than an empty app. */
export class ErrorBoundary extends Component<Props, State> {
  state: State = { failed: false };

  static getDerivedStateFromError(): State {
    return { failed: true };
  }

  componentDidCatch(error: Error, info: ErrorInfo): void {
    // Intentionally local console reporting; no telemetry or personal data upload.
    console.error('Invisible Borders failed to render', error, info.componentStack);
  }

  render(): ReactNode {
    if (this.state.failed) {
      return (
        <main className="inner-scene error-scene" role="alert">
          <p className="kicker mono">ERROR / THE ATLAS IS FOLDED</p>
          <h1 className="display">WRONG TURN.<br/><span>TRY AGAIN.</span></h1>
          <p>A page failed to render. Reload the app to reopen the atlas.</p>
          <button type="button" className="button button--dark" onClick={() => window.location.reload()}>
            REOPEN THE ATLAS <span aria-hidden="true">↩</span>
          </button>
        </main>
      );
    }
    return this.props.children;
  }
}
