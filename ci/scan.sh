#!/usr/bin/env bash
set -e
label="$1"
mkdir -p shots
docker run --rm --network host -e SONAR_HOST_URL=http://localhost:9000 -e SONAR_TOKEN="$SQ_TOKEN" \
  -v "$PWD:/usr/src" sonarsource/sonar-scanner-cli | grep -E "Quality profile|source file|EXECUTION|ERROR|WARN"
for i in $(seq 1 60); do
  pending=$(curl -s -u "$SQ_TOKEN:" "http://localhost:9000/api/ce/component?component=variant-2" | jq '.queue | length')
  [ "$pending" = "0" ] && break
  sleep 3
done
curl -s -u "$SQ_TOKEN:" "http://localhost:9000/api/measures/component?component=variant-2&metricKeys=bugs,vulnerabilities,code_smells,cognitive_complexity,duplicated_lines_density,ncloc" \
  | jq -r '.component.measures[] | "\(.metric)=\(.value)"' | sort | tee "shots/$label-measures.txt"
curl -s -u "$SQ_TOKEN:" "http://localhost:9000/api/issues/search?components=variant-2&resolved=false&ps=100" \
  | jq -r '.issues[] | "\(.line // "-")\t\(.rule)\t\(.severity)\t\(.message)"' | sort -n | tee "shots/$label-issues.txt"
