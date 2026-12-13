# Re-evaluate the M2 WCS contrast and joint Wald test using saved estimates.
arg <- grep("^--file=", commandArgs(), value=TRUE)
setwd(dirname(normalizePath(sub("^--file=", "", arg))))
out <- "../../reports/tables"
read_result <- function(name) read.csv(file.path(out, paste0(name, ".csv")))
term <- subset(read_result("he_so_day_du"), model=="M2" & term=="wcs_catmid")
test <- subset(read_result("wald"), model=="M2")
diagnostic <- subset(read_result("chan_doan"), model=="M2")
stopifnot(nrow(term)==1, nrow(test)==1, nrow(diagnostic)==1)
df <- c(test$df2, diagnostic$df - (diagnostic$rank - 1))
stopifnot(all(df>0))
critical <- qt(.975, df)
result <- data.frame(method=c("design","residual"), df=df, OR=term$OR,
                     lo=exp(term$beta-critical*term$se),
                     hi=exp(term$beta+critical*term$se),
                     p_joint=pf(test$F, test$df1, df, lower.tail=FALSE))
stopifnot(isTRUE(all.equal(result$p_joint[1],test$p)))
write.csv(result,file.path(out,"bac_tu_do_M2.csv"),row.names=FALSE)
print(result,row.names=FALSE)
