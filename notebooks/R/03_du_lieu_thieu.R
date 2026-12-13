# Fits survey logistic on each completed adult domain and combines estimates.
arg <- grep("^--file=",commandArgs(),value=TRUE)
setwd(dirname(normalizePath(sub("^--file=","",arg))))
source("02_logistic.R",local=TRUE)
library(mice)
idx <- which(d$eligible==1)
fields <- c("age","stroke","wcs_cat","sjl","wd_cat","female","race","edu","pir",
            "employed","smoke","alcohol","active","bmi","htn","diabetes")
z <- d[idx,fields]
# The stratum/PSU interaction uniquely identifies each masked cluster.
z$cluster <- interaction(d$SDMVSTRA[idx],d$SDMVPSU[idx],drop=TRUE)
z$logweight <- log(d$WTMECPRP[idx])
method <- make.method(z)
method[] <- ""
missing <- names(which(colSums(is.na(z))>0))
stopifnot(!any(missing %in% c("stroke","wcs_cat","sjl","wd_cat","age","cluster","logweight")))
# Predictive mean matching draws an observed donor, preserving binary and
# ordinal codes. Factor education is encoded in its natural ordinal order.
z$edu <- as.numeric(as.character(z$edu))
method[missing] <- "pmm"
imp <- mice(z,m=30,maxit=5,method=method,seed=20261210,printFlag=FALSE)
if (!is.null(imp$loggedEvents)) save_table(imp$loggedEvents,"imputation_events")
save_table(as.data.frame.table(imp$chainMean,responseName="mean"),"imputation_chain")
results <- vector("list",imp$m)
for (i in seq_along(results)) {
  tmp <- d
  zz <- mice::complete(imp,i)
  for (v in missing) {
    if (v=="edu") {
      tmp$edu[idx] <- as.character(zz$edu)
    } else tmp[[v]][idx] <- zz[[v]]
  }
  sub <- subset(design(tmp),eligible==1)
  stopifnot(!anyNA(sub$variables[fields]))
  results[[i]] <- fit(f2,sub)
}
df <- degf(sub)
b <- lapply(results,coef)
u <- lapply(results,vcov)
rows <- lapply(names(b[[1]]),function(term) {
  pooled <- pool.scalar(sapply(b,"[[",term),sapply(u,function(mat)mat[term,term]),n=df+1,k=1)
  beta <- pooled$qbar; se <- sqrt(pooled$t); crit <- qt(.975,pooled$df)
  data.frame(term=term,OR=exp(beta),lo=exp(beta-crit*se),hi=exp(beta+crit*se),
             p=2*pt(-abs(beta/se),pooled$df),df=pooled$df,n=length(idx),cases=sum(z$stroke))
})
save_table(do.call(rbind,rows),"imputation_or")
terms <- grep("^wcs_cat",names(b[[1]]),value=TRUE)
joint <- mitml::testConstraints(qhat=lapply(b,function(x)x[terms]),
  uhat=lapply(u,function(x)x[terms,terms]),constraints=terms,df.com=df,method="D1")
save_table(as.data.frame(joint$test),"imputation_wald")
print(joint)
writeLines(capture.output(sessionInfo()),file.path(out,"phien_ban_MI.txt"))
