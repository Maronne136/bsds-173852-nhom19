# Run: Rscript 02_logistic.R (survey, mice). Inputs from notebooks/python/clean.py.
arg <- grep("^--file=", commandArgs(), value=TRUE)
if (sys.nframe()==0) setwd(dirname(normalizePath(sub("^--file=", "", arg))))
.libPaths(c(file.path(getwd(), ".Rlib"), .libPaths()))
library(survey)
library(splines)
out <- "../../reports/tables"
save_table <- function(x, name) write.csv(x, file.path(out, paste0(name,".csv")), row.names=FALSE, na="")
d <- read.csv("../../data/raw/du_lieu_phan_tich.csv", na.strings=c("","NA"))
d <- subset(d, WTMECPRP > 0 & !is.na(SDMVSTRA) & !is.na(SDMVPSU))
d$wcs_cat <- factor(d$wcs_cat,levels=c("ref","neg","mid","high"))
d$wd_cat <- factor(d$wd_cat,levels=c("7to8","lt6","6to7","ge8"))
d$race <- relevel(factor(d$race), "3")
d$edu <- relevel(factor(d$edu), "2")
design <- function(data) svydesign(ids=~SDMVPSU,strata=~SDMVSTRA,weights=~WTMECPRP,nest=TRUE,data=data)
des <- design(d)
cc <- subset(des, complete==1)
kn <- as.numeric(coef(svyquantile(~age,cc,c(.1,.5,.9),ci=FALSE)))
# Linear tails beyond the two outer knots.
age_basis <- function(v) ns(v,knots=kn[2],Boundary.knots=kn[c(1,3)])
f1 <- stroke ~ wcs_cat + wd_cat + age_basis(age) + female + race + edu + pir + employed + smoke + alcohol + active + bmi
f2 <- update(f1,.~.+sjl)
f3 <- update(f2,.~.+htn+diabetes)
fit <- function(f,subdes) {
  model <- svyglm(f,subdes,family=quasibinomial())
  stopifnot(model$converged,all(is.finite(coef(model))),all(is.finite(vcov(model))))
  model
}
fits <- lapply(list(M1=f1,M2=f2,M3=f3),fit,subdes=cc)
est <- function(model, label, subdes) {
  df <- degf(subdes)
  b <- coef(model); se <- sqrt(diag(vcov(model))); t <- qt(.975,df)
  data.frame(model=label,term=names(b),beta=unname(b),se=unname(se),OR=exp(b),lo=exp(b-t*se),
             hi=exp(b+t*se),p=2*pt(-abs(b/se),df),df=df,n=nrow(subdes$variables),
             cases=sum(subdes$variables$stroke),row.names=NULL)
}
wald <- function(model,subdes,name) {
  wt <- regTermTest(model,~wcs_cat,df=degf(subdes),method="Wald")
  data.frame(model=name,F=as.numeric(wt$Ftest),df1=wt$df,df2=wt$ddf,p=wt$p)
}
all_or <- do.call(rbind,Map(function(m,n) est(m,n,cc),fits,names(fits)))
all_wald <- do.call(rbind,Map(function(m,n) wald(m,cc,n),fits,names(fits)))
save_table(all_or,"he_so_day_du")
save_table(all_wald,"wald")
group_stats <- function(z) {
  value <- svymean(~age+employed+wd+we+wcs+sjl+stroke+female+bmi+pir+active+smoke+alcohol+htn+diabetes+race+edu,z)
  ci <- confint(value,df=degf(z))
  data.frame(term=names(coef(value)),mean=unname(coef(value)),lo=ci[,1],hi=ci[,2],row.names=NULL)
}
desc <- do.call(rbind,lapply(levels(d$wcs_cat),function(g){
  sub <- subset(cc,wcs_cat==g)
  cbind(group=g,group_stats(sub))
}))
save_table(desc,"mo_ta")
measure <- c("age","employed","wd","we","sjl","stroke","female","bmi","pir","active","smoke","alcohol","htn","diabetes")
tests <- sapply(measure,function(v){
  m <- svyglm(reformulate("wcs_cat",v),cc)
  regTermTest(m,~wcs_cat,df=degf(cc))$p
})
save_table(data.frame(term=names(tests),p=tests),"kiem_dinh_mo_ta")
pair <- cov2cor(as.matrix(svyvar(~wcs+sjl+wd,cc)))
save_table(data.frame(term=rownames(pair),pair),"tuong_quan")
X <- model.matrix(fits$M2)[,-1,drop=FALSE]
ww <- weights(cc)
C <- cov.wt(X,wt=ww,cor=TRUE)$cor
save_table(data.frame(term=colnames(X),vif=diag(solve(C))),"vif")
diag <- data.frame(model=names(fits),rank=sapply(fits,function(m)m$rank),df=degf(cc),
  strata=length(unique(cc$variables$SDMVSTRA)),psu=nrow(unique(cc$variables[c("SDMVSTRA","SDMVPSU")])),
  k1=kn[1],k2=kn[2],k3=kn[3],converged=sapply(fits,function(m)m$converged))
save_table(diag,"chan_doan")
sens <- list(); sensitivity_wald <- list()
add_sens <- function(name,subdes,formula=f2){
  m <- fit(formula,subdes)
  sens[[name]] <<- subset(est(m,name,subdes),grepl("^wcs_cat",term))
  sensitivity_wald[[name]] <<- wald(m,subdes,name)
}
add_sens("employed",subset(cc,employed==1),update(f2,.~.-employed))
add_sens("duration",subset(cc,wd>=4 & wd<=12 & we>=4 & we<=12))
use_round <- subset(cc,!is.na(SLD012)&!is.na(SLD013))
add_sens("matched_round",use_round)
rounddes <- update(use_round,wcs_cat=relevel(cut(SLD013-SLD012,c(-Inf,0,1,2,Inf),right=FALSE,labels=c("neg","ref","mid","high")),"ref"))
add_sens("rounded",rounddes)
alt <- update(cc,wcs_cat=factor(ifelse(wcs<=0,"ref",ifelse(wcs<2,"pos2",ifelse(wcs<3,"two3","ge3"))), levels=c("ref","pos2","two3","ge3")))
add_sens("alternative",alt)
resp <- subset(cc,!is.na(snore)&!is.na(apnea))
add_sens("matched_resp",resp)
add_sens("resp",resp,update(f2,.~.+snore+apnea))
save_table(do.call(rbind,sens),"do_nhay")
save_table(do.call(rbind,sensitivity_wald),"wald_do_nhay")
print(subset(all_or,model=="M2" & grepl("wcs_cat|sjl",term)))
print(all_wald)
writeLines(capture.output(sessionInfo()),file.path(out,"phien_ban_R.txt"))
