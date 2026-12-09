# Codex で開始する前の確認

Linux の Docker、Python 3.11 以上、インストール済みの Codex CLI を使います。
実測したバージョンと条件はフレームワークの `hosts/codex/MEASURED.md` を参照してください。
アダプターは `.codex/config.toml` を配置せず、既存の接続先とモデルを使います。
Bedrock の確認に `codex login status` だけを使いません。実際の応答を確認します。

## Docker 実行環境

初期化した仕様リポジトリで、配置された Dockerfile からイメージを構築します。

```bash
docker build -t reverse-spec-codex-validation:20261208 \
  -f spec-extraction/03-audit/codex-container/container.Dockerfile \
  spec-extraction/03-audit/codex-container
```

タスクを記載したファイルと、新規又は空の出力ディレクトリを用意します。
原典と仕様リポジトリは別のディレクトリにします。

```bash
python3 spec-extraction/03-audit/codex-container/container-run.py \
  --source /absolute/path/to/source \
  --workspace /absolute/path/to/specifications \
  --prompt-file /absolute/path/to/task.md \
  --output /absolute/path/to/new-run-output
```

`~/.aws/config` の `credential_process` が `/usr/local/bin/aws` を使う構成では、
必要に応じて `--credential-bin` に AWS CLI の配布ディレクトリを指定します。
実測では `/usr/local/aws-cli/v2/2.36.45/dist` を読み取り専用で渡しました。
認証用ファイルとクライアント設定を出力先や Git へ複製しないでください。
一時クライアント状態は実行後に削除します。

実行器は呼出し元の Git 作者名とメールアドレスを、そのコンテナの環境変数へ渡します。
Git の全体設定、認証情報、署名鍵は複製しません。作者情報がない場合は作成せず、
Git の保存操作が失敗したら利用者の手順に従って停止します。
イメージは起動前に ID へ解決します。タグが実行中に更新されても起動対象は変わりません。

`--cwd` では仕様リポジトリ内の作業ディレクトリを指定できます。
`--agents-limit` はネイティブ子エージェントの上限を正の整数で指定します。
どちらも省略できます。これらの指定で既存のモデルやプロバイダーは変更しません。

セッションの実ツール呼出しを調べる場合だけ `--capture-rollout` を指定します。
通常は一時セッションを使います。この指定では新しいクライアント状態を保持して実行し、
終了後にセッション記録だけを専用出力先の `rollouts/` へ保存して、一時状態を削除します。
設定と認証のファイルは保存対象に含めません。セッションには依頼文やツール出力、
プロバイダー固有の値が含まれるため、生の記録を Git や公開資料へ含めないでください。

## 原典だけを使う別 CLI 検証

上のコマンドから `--workspace` を外します。`--read-dir` も指定しません。
主張本文と原典位置だけをタスクファイルに記載し、出力先は新しく作ります。
全体の網羅性を調べる検証では必要な仕様・グラフのフォルダーだけを
`--read-dir` で指定します。役ごとの範囲は `HOST.md` に従います。

通常の Codex サンドボックスが起動しない場合、権限の自動拡張や自動無効化は
行いません。この Docker 起動方法を明示的に選ぶか、未実施の記録を残します。
今回の Linux ホストでは通常サンドボックスの起動は失敗しました。
別の OS や Codex のバージョンへ、その結果や Docker の実測を広げません。
