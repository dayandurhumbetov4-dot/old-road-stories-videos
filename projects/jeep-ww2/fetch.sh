R=repos/dayandurhumbetov4-dot/old-road-stories-videos
mkdir -p dlz img_gh
gh api "$R/actions/runs/$1/artifacts?per_page=100" --jq '.artifacts[]|"\(.id) \(.name)"' | while read id n; do
  [ -f dlz/$n.zip ] && continue
  gh api $R/actions/artifacts/$id/zip > dlz/$n.zip && unzip -oq dlz/$n.zip -d img_gh
done
ls img_gh | wc -l
