# Rscript --vanilla notebooks/R/full.R, chạy từ gốc kho
packages <- c("survey","mice","mitml")
missing <- packages[!vapply(packages,requireNamespace,logical(1),quietly=TRUE)]
if(length(missing)) stop(paste("Cần cài",paste(missing,collapse=", ")))
for (s in c("03_du_lieu_thieu.R","06_bac_tu_do.R")){
 status <- system2(file.path(R.home("bin"),"Rscript"),c("--vanilla",file.path("notebooks/R",s)))
 if(status!=0) stop(s)
}
