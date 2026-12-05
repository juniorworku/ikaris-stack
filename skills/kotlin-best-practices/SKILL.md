---
name: kotlin-best-practices
description: Kotlin and Jetpack Compose best practices for Android apps. Use when reading or editing any .kt or .kts file.
paths: ["**/*.kt", "**/*.kts"]
disable-model-invocation: true
---

# Kotlin best practices

Apply the [type-system-discipline](../../principles/principle-type-system-discipline.md) principle first. The project's lint, detekt or ktlint config and its `CLAUDE.md` win over this table.

| Rule | Summary |
|------|---------|
| Sealed variants | Model state and events as `sealed interface` hierarchies with `data class` or `data object` members. `when` over them is exhaustive with no `else`, so a new variant fails the build. |
| Value classes | Brand primitives with `@JvmInline value class DeviceId(val raw: String)`. Validate in a factory, not at every use. |
| Null safety | No `!!` in shipped code. Model absence in the type or handle it at the boundary. `lateinit` only for framework-injected fields. |
| Parse at the boundary | Network and storage payloads decode into typed models (kotlinx.serialization or the project's library) in one place. A `JSONObject` or `Map<String, Any?>` stops there. Wire key names live in one spot shared with the other side's contract test. |
| Immutable state | `val`, read-only collections, and `copy()` for updates. UI state is one immutable data class per screen, exposed as `StateFlow`. |
| Unidirectional flow | Composables take state and emit events. They don't own business logic or call the network. Hoist state to the ViewModel or a state holder. |
| Compose stability | Pass stable, immutable parameters. `remember` derived values and lambdas that capture changing state. Use `key` in lazy lists. No side effects in composition: use `LaunchedEffect` or `DisposableEffect` with correct keys. |
| Structured concurrency | Launch in `viewModelScope`, `lifecycleScope` or an owned `CoroutineScope`. No `GlobalScope`. Inject dispatchers so tests use a test dispatcher. Respect cancellation: don't catch `CancellationException`. |
| Errors | Use `Result` or a sealed outcome at boundaries that can fail. Don't swallow exceptions in `catch (e: Exception) {}`. |
| Real tests | JVM unit tests for logic with fakes for the clock, network and platform. Robolectric or instrumented tests only for platform behavior. Assert observable state, not call counts. |
| Logging | Tagged `Log` (or the project's logger) with context. Never log tokens, keys or personal data. |
| Build checks | Run the project's validate script (tests, assemble, lint) before commit. Fix new lint warnings rather than baselining them. |
